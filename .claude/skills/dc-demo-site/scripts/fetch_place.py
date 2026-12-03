#!/usr/bin/env python3
"""Googleマップのリンクから店舗情報を取得して place.json を作る。

使い方:
  export GOOGLE_MAPS_API_KEY=xxxx   (Places API (New) を有効にしたキー)
  python3 fetch_place.py "https://maps.app.goo.gl/xxxx" --out out/<slug>/place.json

APIキーがない場合は、リンクから読み取れる店名・座標だけを出力し、
残りはブラウザで地図ページを読んで埋めるよう案内する。
標準ライブラリのみで動く。
"""
import argparse
import datetime
import json
import os
import re
import sys
import urllib.error
import urllib.parse
import urllib.request

UA = "Mozilla/5.0 (Macintosh; Intel Mac OS X 14_0) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/130 Safari/537.36"
API = "https://places.googleapis.com/v1"
DETAIL_FIELDS = ",".join([
    "id", "displayName", "formattedAddress", "shortFormattedAddress", "addressComponents",
    "nationalPhoneNumber", "internationalPhoneNumber", "regularOpeningHours",
    "primaryType", "primaryTypeDisplayName", "types", "rating", "userRatingCount",
    "websiteUri", "googleMapsUri", "priceLevel", "priceRange", "editorialSummary",
    "reviews", "location", "businessStatus", "parkingOptions",
])
DAYS = ["月", "火", "水", "木", "金", "土", "日"]


def resolve_url(url: str) -> str:
    """短縮リンク(maps.app.goo.gl, goo.gl/maps)を展開する。同意画面に飛んだ場合は continue を取り出す。"""
    if not re.search(r"(maps\.app\.goo\.gl|goo\.gl/maps)", url):
        return url
    req = urllib.request.Request(url, headers={"User-Agent": UA})
    try:
        with urllib.request.urlopen(req, timeout=20) as r:
            final = r.geturl()
    except urllib.error.HTTPError as e:
        final = e.geturl() or url
    q = urllib.parse.parse_qs(urllib.parse.urlparse(final).query)
    if "consent.google" in final and "continue" in q:
        final = q["continue"][0]
    return final


def parse_url(url: str) -> dict:
    """URLから店名・座標・cid・place_id を取り出す。"""
    out = {"name": None, "lat": None, "lng": None, "cid": None, "place_id": None, "query": None}
    u = urllib.parse.urlparse(url)
    q = urllib.parse.parse_qs(u.query)
    m = re.search(r"/maps/place/([^/@]+)", u.path)
    if m:
        out["name"] = urllib.parse.unquote_plus(m.group(1)).strip()
    m = re.search(r"!3d(-?\d+\.\d+)!4d(-?\d+\.\d+)", url)  # 店舗ピンの座標(優先)
    if not m:
        m = re.search(r"@(-?\d+\.\d+),(-?\d+\.\d+)", url)  # 地図の中心
    if m:
        out["lat"], out["lng"] = float(m.group(1)), float(m.group(2))
    if "cid" in q:
        out["cid"] = q["cid"][0]
    for key in ("query_place_id", "place_id"):
        if key in q:
            out["place_id"] = q[key][0]
    m = re.search(r"!19s(ChIJ[\w-]+)", url)
    if m and not out["place_id"]:
        out["place_id"] = m.group(1)
    if "q" in q and not out["name"]:
        out["query"] = q["q"][0]
    if "query" in q and not out["name"]:
        out["query"] = q["query"][0]
    return out


def api(method: str, path: str, key: str, fields: str, body: dict | None = None) -> dict:
    data = json.dumps(body).encode() if body is not None else None
    req = urllib.request.Request(API + path, data=data, method=method, headers={
        "X-Goog-Api-Key": key,
        "X-Goog-FieldMask": fields,
        "Content-Type": "application/json",
        "Accept-Language": "ja",
    })
    try:
        with urllib.request.urlopen(req, timeout=30) as r:
            return json.load(r)
    except urllib.error.HTTPError as e:
        sys.exit(f"Places API エラー {e.code}: {e.read().decode(errors='ignore')[:500]}")


def find_place_id(info: dict, key: str) -> str:
    if info["place_id"]:
        return info["place_id"]
    text = info["name"] or info["query"]
    if not text and info["cid"]:
        sys.exit("このリンクは cid 形式で店名が読めません。Googleマップで店を開き『共有』のリンクを使ってください。")
    if not text:
        sys.exit("リンクから店名を読み取れませんでした。店のページを開いて『共有』からコピーしたリンクを使ってください。")
    body = {"textQuery": text, "languageCode": "ja", "regionCode": "JP", "pageSize": 3}
    if info["lat"] is not None:
        body["locationBias"] = {"circle": {"center": {"latitude": info["lat"], "longitude": info["lng"]}, "radius": 300.0}}
    res = api("POST", "/places:searchText", key, "places.id,places.displayName,places.formattedAddress", body)
    places = res.get("places") or []
    if not places:
        sys.exit(f"『{text}』に一致する店が見つかりませんでした。")
    if len(places) > 1:
        print("候補が複数ありました。1件目を使います:", file=sys.stderr)
        for p in places:
            print("  -", p.get("displayName", {}).get("text"), "/", p.get("formattedAddress"), file=sys.stderr)
    return places[0]["id"]


def fmt_hours(opening: dict | None):
    if not opening:
        return None, None
    rows = []
    for line in opening.get("weekdayDescriptions") or []:
        # 例: "月曜日: 11時00分～15時00分" → day=月, text=11:00〜15:00
        m = re.match(r"(.)曜日[:：]\s*(.*)", line)
        if m:
            text = m.group(2)
            text = re.sub(r"(\d{1,2})時(\d{2})分", r"\1:\2", text).replace("～", "〜").replace("~", "〜")
            rows.append({"day": m.group(1), "text": text})
        else:
            rows.append({"day": None, "text": line})
    closed = [r["day"] for r in rows if r["day"] and ("定休日" in r["text"] or "休業" in r["text"])]
    return rows or None, ("・".join(closed) + "曜日") if closed else None


def normalize(d: dict) -> dict:
    hours, closed = fmt_hours(d.get("regularOpeningHours"))
    phone = d.get("nationalPhoneNumber")
    comps = d.get("addressComponents") or []
    postal = next((c.get("longText") for c in comps if "postal_code" in c.get("types", [])), None)
    locality = next((c.get("longText") for c in comps if "locality" in c.get("types", [])), None)
    addr = d.get("formattedAddress") or ""
    addr = re.sub(r"^日本、?\s*", "", addr)
    addr = re.sub(r"〒\d{3}-\d{4}\s*", "", addr)
    pr = d.get("priceRange")
    price = None
    if pr:
        lo = pr.get("startPrice", {}).get("units")
        hi = pr.get("endPrice", {}).get("units")
        if lo or hi:
            price = f"{int(lo):,}〜{int(hi):,}円" if lo and hi else f"{int(lo or hi):,}円〜"
    loc = d.get("location") or {}
    return {
        "name": (d.get("displayName") or {}).get("text"),
        "name_kana": None,
        "category": (d.get("primaryTypeDisplayName") or {}).get("text"),
        "types": d.get("types") or [],
        "address": addr or None,
        "postal_code": postal,
        "area": locality,
        "phone": phone,
        "phone_digits": re.sub(r"\D", "", phone) if phone else None,
        "hours": hours,
        "closed_days": closed,
        "rating": d.get("rating"),
        "review_count": d.get("userRatingCount"),
        "review_points": [],
        "price_level": price,
        "menu": [],
        "strengths": [],
        "website": d.get("websiteUri"),
        "google_maps_url": d.get("googleMapsUri"),
        "lat": loc.get("latitude"),
        "lng": loc.get("longitude"),
        "business_status": d.get("businessStatus"),
        "sources": ["google_places_api"],
        "fetched_at": datetime.date.today().isoformat(),
        "notes": None,
        "_raw": {
            "editorialSummary": (d.get("editorialSummary") or {}).get("text"),
            "parkingOptions": d.get("parkingOptions"),
            "reviews": [
                {"rating": r.get("rating"), "text": (r.get("text") or {}).get("text"),
                 "when": r.get("relativePublishTimeDescription")}
                for r in (d.get("reviews") or [])
            ],
        },
    }


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("url")
    ap.add_argument("--out", default="place.json")
    a = ap.parse_args()

    url = resolve_url(a.url.strip())
    info = parse_url(url)
    key = os.environ.get("GOOGLE_MAPS_API_KEY")
    os.makedirs(os.path.dirname(os.path.abspath(a.out)), exist_ok=True)

    if not key:
        partial = {"name": info["name"] or info["query"], "lat": info["lat"], "lng": info["lng"],
                   "google_maps_url": url, "sources": ["map_url_only"],
                   "fetched_at": datetime.date.today().isoformat()}
        with open(a.out, "w", encoding="utf-8") as f:
            json.dump(partial, f, ensure_ascii=False, indent=2)
        print(f"GOOGLE_MAPS_API_KEY が無いので、リンクから読めた分だけ {a.out} に保存しました。")
        print("残りの項目はブラウザで地図ページを開いて埋めてください（references/place-schema.md）。")
        print(f"展開後のURL: {url}")
        return

    pid = find_place_id(info, key)
    detail = api("GET", f"/places/{pid}?languageCode=ja&regionCode=JP", key, DETAIL_FIELDS)
    place = normalize(detail)
    with open(a.out, "w", encoding="utf-8") as f:
        json.dump(place, f, ensure_ascii=False, indent=2)
    print(f"保存しました: {a.out}")
    print(f"店名: {place['name']} / {place['category']} / {place['address']}")
    if place["website"]:
        print(f"注意: 既にWebサイトがあります → {place['website']}")
    if place["business_status"] and place["business_status"] != "OPERATIONAL":
        print(f"注意: 営業状態が {place['business_status']} です（休業・閉業の可能性）")


if __name__ == "__main__":
    main()
