#!/usr/bin/env python3
"""プロ版デモ（10万円プラン水準）の厳しめ機械監査。目視監査の前に必ず通す。

使い方: /home/hatch/work/pwv/bin/python tools/formats/audit_pro.py demo-lp/<日付>/<slug>
  （playwright が入った python で実行。PLAYWRIGHT 無しの環境では pip install playwright）
出力: 項目ごとの OK/NG と、/tmp/audit/<slug>/ にスクショ
  m_full.png（390px 全体・出現アニメ完了後）／m_fv.png（390px 1画面目）
  d_full.png（1440px 全体）／d_fv.png（1440px 1画面目）
NG が1つでもあれば終了コード1。
"""
import json, re, subprocess, sys
from pathlib import Path
from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parents[2]
PLAN_RE = re.compile(r"[0-9０-９一二三四五六七八九十]+万円\s*(?:<wbr>)?\s*プラン|機能イメージ|この見本の内容|全プラン共通|PRO\s*PLAN|(?:シンプル|こだわり|プロ|ライト|スタンダード)\s*プラン|制作費|MISERU\+の料金|月額\s*[0-9,０-９]+\s*円", re.I)
res = []

def check(ok, name, detail=""):
    res.append(ok)
    print(("OK " if ok else "NG ") + name + (f"  ({detail})" if detail else ""))

def main():
    d = (ROOT / sys.argv[1]).resolve() if not Path(sys.argv[1]).is_absolute() else Path(sys.argv[1])
    slug = d.name
    out = Path("/tmp/audit") / slug; out.mkdir(parents=True, exist_ok=True)
    html = (d / "index.html").read_text(encoding="utf-8")
    text = re.sub(r"<script.*?</script>|<style.*?</style>", "", html, flags=re.S)
    hits = sorted(set(m.group(0) for m in PLAN_RE.finditer(html)))
    check(not hits, "料金・プラン表示（○万円プラン／機能イメージ／制作費 等）がない", "、".join(hits))
    check("noindex" in html, "noindex")
    pj = d / "place.json"
    check(pj.exists(), "place.json がある")
    if pj.exists():
        p = json.loads(pj.read_text(encoding="utf-8"))
        name = p.get("name", "")
        check(bool(name) and name in text, "店名が本文に入っている", name)
        check(bool(p.get("kata")), "place.json に選んだ型（kata）と理由が書いてある", str(p.get("kata", ""))[:60])
        if p.get("phone"):
            check(p["phone"] in text, "電話番号が本文に入っている", p["phone"])
        if p.get("address"):
            check(p["address"][:8] in text, "住所が本文に入っている", p["address"][:20])
    check(len(re.findall(r"<section", html)) >= 8, "セクション8つ以上（プロ水準の構成量）", str(len(re.findall(r"<section", html))))
    imgs = re.findall(r'<img[^>]+src="([^"]+)"', html)
    check(len(imgs) >= 8, "画像8枚以上（トップ＋10枚までのプロ水準）", str(len(imgs)))
    for s in imgs:
        if not s.startswith("http") and not s.startswith("data:"):
            f = d / s
            if not f.exists(): check(False, "画像ファイルが存在する", s)
            elif f.stat().st_size > 350_000: check(False, "画像は350KB以下", f"{s} {f.stat().st_size//1000}KB")
    # 動き
    check("coverflow" in html.lower() or "cov" in html, "カバーフロー（またはそれに準じる写真の3D切替）がある")
    check("IntersectionObserver" in html, "スクロール出現アニメがある")
    check("prefers-reduced-motion" in html, "動きを減らす設定に対応")

    with sync_playwright() as pw:
        b = pw.chromium.launch()
        for tag, vp, mob in (("m", {"width": 390, "height": 844}, True), ("d", {"width": 1440, "height": 900}, False)):
            ctx = b.new_context(viewport=vp, is_mobile=mob, has_touch=mob, device_scale_factor=1)
            pg = ctx.new_page(); errs = []
            pg.on("pageerror", lambda e: errs.append("pageerror: " + str(e)[:120]))
            pg.on("console", lambda m: m.type == "error" and not re.search(r"fonts\.g|ERR_|net::|Failed to load resource", m.text) and errs.append("console: " + m.text[:120]))
            pg.goto((d / "index.html").as_uri(), wait_until="load"); pg.wait_for_timeout(2500)
            pg.screenshot(path=str(out / f"{tag}_fv.png"))
            # 文字帯がスクロールに引っぱられないか：静止時と、スクロール中の同じ時間での移動量を比べる
            mq = pg.evaluate("""async()=>{const els=[...document.querySelectorAll('.mq div,.mq2 div,[class*=marquee] > *,[class*=mq] > div')].filter(e=>e.offsetParent!==null||e.getClientRects().length);
              if(!els.length)return null;const e=els[0];const px=()=>new DOMMatrix(getComputedStyle(e).transform).m41;
              const w=ms=>new Promise(r=>setTimeout(r,ms));
              e.scrollIntoView({block:'center'});await w(400);let a=px();await w(1000);const still=Math.abs(px()-a);
              a=px();for(let i=0;i<10;i++){scrollBy(0,i%2?-120:120);await w(100)}const moving=Math.abs(px()-a);scrollTo(0,0);return {still,moving,n:els.length}}""")
            if mq is None:
                check(False, f"[{tag}] 流れる文字帯がある")
            else:
                ok = mq["still"] > 1 and abs(mq["moving"] - mq["still"]) <= max(6, mq["still"] * 0.35)
                check(ok, f"[{tag}] 文字帯がスクロール非連動の一定速度", f"静止1秒 {mq['still']:.1f}px／スクロール中1秒 {mq['moving']:.1f}px")
            # 全体を下までスクロールして出現アニメを発火
            pg.evaluate("async()=>{for(let y=0;y<document.body.scrollHeight;y+=200){scrollTo(0,y);await new Promise(r=>setTimeout(r,150))}await new Promise(r=>setTimeout(r,3000));scrollTo(0,0)}")
            pg.wait_for_timeout(800)
            ov = pg.evaluate("()=>{const W=document.documentElement.clientWidth;const bad=[...document.querySelectorAll('body *')].filter(e=>{const r=e.getBoundingClientRect();const s=getComputedStyle(e);if(!r.width||s.position==='fixed')return false;let p=e.parentElement;while(p){const o=getComputedStyle(p).overflowX;if(o==='hidden'||o==='auto'||o==='scroll'||o==='clip')return false;p=p.parentElement}return r.right>W+2}).slice(0,5).map(e=>e.tagName+'.'+e.className);return {sw:document.documentElement.scrollWidth,W,bad}}")
            check(ov["sw"] <= ov["W"] + 1 and not ov["bad"], f"[{tag}] 横はみ出しがない", f"scrollWidth {ov['sw']} / {ov['W']} {ov['bad']}")
            broken = pg.evaluate("()=>[...document.images].filter(i=>i.complete&&i.naturalWidth===0&&!/^https?:/.test(i.getAttribute('src')||'')).map(i=>i.getAttribute('src'))")
            check(not broken, f"[{tag}] 壊れた画像がない", ", ".join(broken[:5]))
            hidden = pg.evaluate("()=>[...document.querySelectorAll('.rv,.rvi,.jx,[class*=reveal]')].filter(e=>e.getClientRects().length&&parseFloat(getComputedStyle(e).opacity)<0.5).length")
            if hidden:  # 速すぎて監視が取りこぼした場合に備え、ゆっくりもう1回
                pg.evaluate("async()=>{for(let y=0;y<document.body.scrollHeight;y+=150){scrollTo(0,y);await new Promise(r=>setTimeout(r,250))}await new Promise(r=>setTimeout(r,3000))}")
                hidden = pg.evaluate("()=>[...document.querySelectorAll('.rv,.rvi,.jx,[class*=reveal]')].filter(e=>e.getClientRects().length&&parseFloat(getComputedStyle(e).opacity)<0.5).map(e=>e.className+':'+e.textContent.trim().slice(0,15))")
                hidden = len(hidden) and hidden
            check(not hidden, f"[{tag}] 出現アニメ後に消えたままの要素がない", str(hidden)[:200])
            check(not errs, f"[{tag}] JSエラーがない", " / ".join(errs[:3]))
            pg.screenshot(path=str(out / f"{tag}_full.png"), full_page=True)
            ctx.close()
        b.close()
    r = subprocess.run([sys.executable if False else "python3", str(ROOT / "tools/formats/check_demo.py"), str(d)], capture_output=True, text=True)
    ng = [l for l in r.stdout.splitlines() if l.startswith("NG")]
    check(not ng, "既存チェック check_demo.py が全部OK", " / ".join(ng[:4]))
    print(f"\n{sum(res)}/{len(res)} OK  スクショ: {out}/")
    sys.exit(0 if all(res) else 1)

if __name__ == "__main__":
    main()
