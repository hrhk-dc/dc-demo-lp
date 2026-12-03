"""実店舗デモ：demo-lp/2026-12-04/kameya-store-kizawa-nw38（お手本 genres/hanyou.py から作成）。かめやストアー（戸田市喜沢の酒・食料品店）。"""
from engine import *
import json, pathlib
SLUG, LABEL, GROUP, ORDER = "shop-kameya-store-kizawa-nw38", "酒・食料品店", "実店舗", 900
RESEARCH = []
OUT = "demo-lp/2026-12-04/kameya-store-kizawa-nw38"
TEMPLATE = "hanyou"
place = json.load(open(pathlib.Path(__file__).parents[3] / OUT / "place.json", encoding="utf-8"))
hero = '<svg class="hero-ill" viewBox="0 0 360 250" role="img" aria-label="町の酒・食料品店のイメージ"><rect width="360" height="250" rx="18" fill="#F3E3C6"/></svg>'
C = {'main': '#4A2A17', 'main2': '#5E3820', 'paper': '#FBF5EA', 'wood': '#F3E3C6', 'acc': '#C8452D', 'ink': '#2A1A10', 'gold': '#E9B44C', 'line': '#e2d3b8', 'on': '#FBF5EA', 'sub': '#6b5846'}
G = dict(
 place=place, title_genre="酒・食料品店",
 description="埼玉県戸田市喜沢の酒・食料品店「かめやストアー」のご案内（営業用サンプル）。10円からの駄菓子、100円ジュース。営業時間9時〜21時、第3水曜定休。電話 048-442-3956。",
 fonts_href="https://fonts.googleapis.com/css2?family=Zen+Maru+Gothic:wght@500;700;900&family=BIZ+UDPGothic:wght@400;700&display=swap",
 font_head='"Zen Maru Gothic",sans-serif', font_body='"BIZ UDPGothic",sans-serif', name_weight=900, colors=C, radius="12px",
 tex=dict(paper="none", wood="none", main="none", alt="none"),
 defs="", area_line="戸田市・喜沢　酒・食料品", name_small="町の酒屋さん", name_big="かめやストアー",
 catch="10円からのお菓子と、<br>100円ジュース。朝9時から夜9時まで。", hero=hero, btn2=("#access", "営業時間を見る"), fixed2=("#access", "アクセス"),
 nav=[("#menu", "取り扱い", "menu"), ("#first", "お支払い", "talk"), ("#faq", "ご質問", "first"), ("#access", "アクセス", "pin")],
 share_title="かめやストアー（戸田市喜沢の酒・食料品店）", schema="LocalBusiness",
 sections=[
  scene("お出かけ前に、<br>ご確認ください。", "営業時間と場所を、まとめました。", [("取り扱い", "お菓子・ジュース<br>お酒", "#menu", ICONS["menu"]), ("お支払い", "地域通貨・<br>商品券も", "#first", ICONS["bag"]), ("ご質問", "気になることを<br>確認できます", "#faq", ICONS["talk"]), ("場所", "営業時間と<br>地図", "#access", ICONS["pin"])], style="tile"),
  price_table("取り扱い", "地域のお店の紹介ページの掲載をもとにしています。品ぞろえと価格は、お店でご確認ください。", [
    ('お菓子・飲み物', [('子ども向けのお菓子', '10円からのものが人気', '10円〜'), ('ジュース', '1本', '100円'), ('缶ジュース', '2本', '110円')]),
    ('お酒・食料品', [('お酒', '品ぞろえはお店にお尋ねください', '要確認'), ('食料品', '品ぞろえはお店にお尋ねください', '要確認')])],
    note="掲載内容は、公開されている紹介ページをもとにしたサンプルです。価格は変わることがあります。"),
  flow("first", "お支払いについて", "現金のほか、戸田市の地域通貨や商品券が使えると紹介されています。", None, "",
       [("現金", "もちろん、現金でお支払いいただけます。"), ("地域通貨「戸田オール」", "戸田市の地域通貨が使えるお店として紹介されています。"), ("戸田市共通商品券・買い物券", "戸田市共通商品券と、戸田市発行の買い物券が使えます。")]),
  reserve("LINEでお知らせ（表示例）", "予約は不要です。臨時休業などのお知らせを、LINEで届けるイメージです。", mode="none", line_text="臨時休業や、お知らせをお届けします（表示例）。"),
  news([("12月04日", "営業時間は9時〜21時です。第3水曜日はお休みです（臨時休業もあります）。")], "定休日は第3水曜日（ほか臨時休業あり）"),
  faq([("営業時間を教えてください", "9時〜21時と紹介されています。来店前にお電話でご確認いただくと安心です。"), ("定休日はいつですか？", "第3水曜日です。ほかに、臨時にお休みすることがあります。"), ("子どもでも買えるお菓子はありますか？", "10円から買えるお菓子があると紹介されています。"), ("地域通貨や商品券は使えますか？", "戸田オール、戸田市共通商品券、戸田市発行の買い物券が使えると紹介されています。"), ("電話番号は？", "048-442-3956 です。"), ("駐車場はありますか？", None)]),
  access(place, "西川口駅西口から歩いて15分ほど", "%E5%9F%BC%E7%8E%89%E7%9C%8C%E6%88%B8%E7%94%B0%E5%B8%82%E5%96%9C%E6%B2%A22%E4%B8%81%E7%9B%AE15-9%20%E3%81%8B%E3%82%81%E3%82%84%E3%82%B9%E3%83%88%E3%82%A2%E3%83%BC", title="営業時間・アクセス"),
 ],
 css="""
.fv h1 .nm{font-size:clamp(34px,10.5vw,92px);white-space:normal;line-height:1.1}
.note{font-size:13px;color:var(--sub);margin-top:10px}
.fv-photo .status{color:#fff;background:rgba(0,0,0,.55);border-color:rgba(255,255,255,.5)}.fv-photo::after{background:linear-gradient(180deg,rgba(20,14,8,.5) 0%,rgba(20,14,8,.58) 45%,rgba(20,14,8,.88) 100%)}
.fv-photo h1,.fv-photo h1 .nm,.fv-photo .area,.fv-photo .kana{color:#fff}
.fv-photo .wrap p:not(.status),.fv-photo .cap,.fv-photo .catch{color:#fff!important}.fv-photo .btn.line{color:#fff!important;border-color:rgba(255,255,255,.85)!important}
""",
 js="",
 ticker=["戸田市喜沢の酒・食料品店", "営業時間 9:00〜21:00　第3水曜定休", "10円からのお菓子・100円ジュース"],
)
G["mq"] = ['戸田市喜沢の酒・食料品店', '10円からのお菓子・100円ジュース', '戸田オール・戸田市共通商品券が使えます']
G["mq_style"] = {"bg": "#C8452D", "fg": "#FFFFFF", "sep": "◆", "sepc": "#E9B44C", "font": "serif"}
