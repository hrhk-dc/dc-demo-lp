# place.json の形

`scripts/fetch_place.py` はこの形で出力する。ブラウザで手作業で作る場合も同じ形にする。分からない項目は `null`（推測で埋めない）。

```json
{
  "name": "店名（Googleの表示名）",
  "name_kana": null,
  "category": "Googleのカテゴリ表示（例：そば店）",
  "types": ["restaurant", "food"],
  "address": "住所（〒なし）",
  "postal_code": "333-0000",
  "area": "市区町村・最寄り駅など、見出しに使える地名",
  "phone": "048-000-0000",
  "phone_digits": "0480000000",
  "hours": [
    {"day": "月", "text": "11:00〜15:00"},
    {"day": "火", "text": "定休日"}
  ],
  "closed_days": "火曜日",
  "rating": 4.2,
  "review_count": 128,
  "review_points": ["口コミで多く触れられている点を自分の言葉で要約（本文の転載はしない）"],
  "price_level": "1,000〜2,000円",
  "menu": [{"name": "品名", "price": "1,100円", "note": null}],
  "strengths": ["強み（根拠のあるものだけ）"],
  "website": null,
  "google_maps_url": "https://maps.google.com/?cid=...",
  "lat": 35.0,
  "lng": 139.0,
  "business_status": "OPERATIONAL",
  "sources": ["google_places_api", "tabelog:https://..."],
  "fetched_at": "2026-11-02",
  "notes": "営業メモ（決裁者の在店時間など）"
}
```

- `phone_digits` はハイフンなしの数字。`tel:` リンクに使う。
- `review_points` と `strengths` は Claude が要約して入れる（スクリプトは口コミ原文を `_raw` に残すだけ）。
- `_raw` にAPIの生データが入る。サイトには使わない。
