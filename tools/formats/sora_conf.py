"""残りのジャンルを、上5つ（寿司・焼き鳥・ラーメン・居酒屋・カフェ）と同じデザインにする設定と、その適用関数。
各 genres/<名前>.py の最後で  apply_sora(globals(), "<名前>")  を呼ぶ。
・デザイン層(SORA)・「強み3つ」・並び順・写真（イラスト→写真）を一括で当てる
・写真は商用利用可の Pexels（配布元URLをそのまま使う。トップだけ img/hero-*.webp を fetch_pexels.py で保存）
CONF の各項目:
  hero: Pexels ID（トップ。img/hero-wide/tall.webp に保存して使う）／photos: [work, 強み1, 強み2, 強み3, 品書き用…] の Pexels ID
  eyebrow/tate/wm: トップの英字・縦書きコピー・透かし英字／alt: トップ写真の説明／str: 強み3つ [(ラベル, 見出し, 説明, 写真の番号, alt)]"""
import re
from engine import photo, PCAP
from sora_struct import strengths, restructure_any, sora_css

def PX(i, w=900, h=600):
    return f"https://images.pexels.com/photos/{i}/pexels-photo-{i}.jpeg?auto=compress&cs=tinysrgb&fit=crop&w={w}&h={h}"

CONF = {}
def add(name, **kw): CONF[name] = kw

add("yakiniku", hero=3997609, photos=[1212277, 8477355, 8935365, 1212277, 8477355],
    alt="炭火の網の上で焼ける牛肉のイメージ写真", eyebrow="USHISHO — CHARCOAL YAKINIKU", tate="炭火で、肉をひと切れずつ。",
    wm={"scene": "Yakiniku", "menu": "Menu", "parts": "Cuts", "access": "Welcome"},
    str=[("仕入れ", "その日の肉を、<br>切って、並べる。", "仕入れた肉は店で切り分けます。<br>部位ごとの味の違いを、お楽しみください。", 2, "霜降りの牛肉を盛った皿のイメージ写真"),
         ("炭火", "網の上で、<br>じっくり焼く。", "炭火の遠赤外線で、中までふっくら。<br>焼き方は、お席でご案内します。", 1, "炭火で焼く肉のイメージ写真"),
         ("おもてなし", "家族でも、<br>一人でも。", "テーブルでもカウンターでも、気兼ねなく。<br>お子様のお取り皿もご用意します。", 3, "網で焼く牛肉のイメージ写真")])
add("soba", hero=2098135, photos=[31318769, 2098131, 36617968, 34239739, 2098131],
    alt="せいろに盛ったそばと天ぷらのイメージ写真", eyebrow="ISHIUSUAN — HAND-MADE SOBA", tate="挽きたて、打ちたて、ゆでたて。",
    wm={"scene": "Soba", "menu": "Menu", "wari": "Soba", "access": "Welcome"},
    str=[("そば粉", "石臼で挽いた、<br>香りのそば。", "玄そばを店で挽いて、その日の分だけ打ちます。<br>そばの香りをそのままお届けします。", 2, "せいろに盛ったそばのイメージ写真"),
         ("つゆ", "そばを引き立てる、<br>かえしとだし。", "かえしは寝かせてから使います。<br>濃すぎず、そばの味が分かるつゆです。", 3, "そばのイメージ写真"),
         ("天ぷら", "揚げたてを、<br>そのままに。", "注文を受けてから揚げます。<br>季節の野菜も、ぜひ。", 4, "そばと天ぷらのイメージ写真")])
add("bakery", hero=25068164, photos=[30667030, 18946615, 20140442, 30667030, 25068164],
    alt="かごに入った焼きたてのパンのイメージ写真", eyebrow="MUGINOWA — BAKERY & PÂTISSERIE", tate="毎朝、焼きたてを。",
    wm={"scene": "Bakery", "menu": "Menu", "yaki": "Fresh", "access": "Welcome"},
    str=[("焼きたて", "毎朝、<br>工房で焼き上げる。", "朝いちばんに焼いたパンを店頭に並べます。<br>焼き上がり時間は、お店でご案内します。", 2, "パンが並ぶ店内のイメージ写真"),
         ("粉と酵母", "素材は、<br>シンプルに。", "粉・水・塩・酵母を大切に。<br>毎日食べても飽きない味をめざしています。", 3, "窓越しのパン屋のイメージ写真"),
         ("品ぞろえ", "食事パンから、<br>お菓子まで。", "朝ごはんのパンも、手みやげの焼き菓子も。<br>ご予約も承ります。", 4, "バゲットが並ぶ棚のイメージ写真")])
add("bistro", hero=38475583, photos=[17749744, 590477, 5710181, 16167168, 17749744],
    alt="テーブルに並ぶパスタとワインのイメージ写真", eyebrow="BISTRO MIMOSA — ITALIAN & FRENCH", tate="今日の皿を、ワインとともに。",
    wm={"scene": "Bistro", "menu": "Menu", "pair": "Pairing", "access": "Welcome"},
    str=[("お料理", "季節の素材で、<br>手作りの一皿。", "パスタもソースも店で仕込みます。<br>旬の素材で、少しずつ品書きが変わります。", 2, "パスタとワインのイメージ写真"),
         ("ワイン", "料理に合わせて、<br>気軽に選べる。", "グラスでも、ボトルでも。<br>迷ったらスタッフにご相談ください。", 3, "パスタを盛った皿のイメージ写真"),
         ("お席", "デートにも、<br>ご家族にも。", "カウンター・テーブル・貸切のご相談まで。<br>記念日のご予約もどうぞ。", 4, "白い器に盛ったパスタのイメージ写真")])
add("chuka", hero=218769, photos=[1860195, 7287719, 8584426, 960856, 7287719],
    alt="焼き餃子と春巻きが並ぶ中華のイメージ写真", eyebrow="FUKURYU — CHINESE & GYOZA", tate="熱々を、ご家族で。",
    wm={"scene": "Chuka", "menu": "Menu", "gyoza": "Gyoza", "access": "Welcome"},
    str=[("餃子", "毎日、手で包む。", "皮も餡も店で作ります。<br>焼き・水・揚げから、お好みで。", 2, "焼き餃子のイメージ写真"),
         ("火力", "強火で、<br>一気に仕上げる。", "炒めものは強火で手早く。<br>歯ざわりと香りを大切にしています。", 3, "箸で持ち上げた餃子のイメージ写真"),
         ("宴会", "みんなで囲む、<br>大皿料理。", "コースもご相談ください。<br>ご家族の集まりにも使えます。", 4, "餃子とお酒のイメージ写真")])
add("teishoku", hero=835814, photos=[884596, 6249398, 1310777, 835814, 884596],
    alt="とんかつと小鉢が並ぶ定食のイメージ写真", eyebrow="MARUYA — TEISHOKU & YOSHOKU", tate="ごはんが、おいしい食堂。",
    wm={"scene": "Teishoku", "menu": "Menu", "higawari": "Today", "access": "Welcome"},
    str=[("ごはん", "炊きたてを、<br>おかわり自由で。", "ごはんと味噌汁は、いつも炊きたて・作りたて。<br>おかわりもどうぞ。", 2, "お弁当のイメージ写真"),
         ("揚げもの", "注文を受けてから、<br>揚げる。", "とんかつもフライも、揚げたてを。<br>衣はさくっと、中はふっくら。", 3, "揚げ物とごはんのイメージ写真"),
         ("日替わり", "毎日変わる、<br>ほっとする一膳。", "日替わり定食は毎朝決まります。<br>お品書きの更新をご覧ください。", 4, "小鉢の並ぶ定食のイメージ写真")])
add("snack", hero=2796105, photos=[17010905, 372959, 5371913, 4691225, 17010905],
    alt="照明に浮かぶ、お酒のボトルが並ぶバーカウンターのイメージ写真", eyebrow="HIDAMARI — SNACK & BAR", tate="今夜も、ゆっくりと。",
    wm={"scene": "Snack", "menu": "Menu", "ryokin": "Price", "access": "Welcome"},
    str=[("安心", "料金が、<br>はっきり分かる。", "セット料金・飲み放題の目安を明記します。<br>はじめての方も安心です。", 2, "ボトルが並ぶバーのイメージ写真"),
         ("お酒", "お好みの一杯を、<br>気軽に。", "ボトルキープも、一杯だけでも。<br>お好みをお伝えください。", 3, "ウイスキーのボトルのイメージ写真"),
         ("ひととき", "常連さんも、<br>はじめての方も。", "カラオケも、お話だけでも。<br>居心地のよい時間をお約束します。", 4, "カウンターでグラスを持つ手のイメージ写真")])

add("beauty", hero=3993133, photos=[13138476, 3993133, 8218487, 13138476, 3993133],
    alt="明るい美容室の店内のイメージ写真", eyebrow="HAIR SALON LIEN — HAIR & CARE", tate="あなたに似合う、をていねいに。",
    wm={"scene": "Hair", "menu": "Menu", "style": "Style", "staff": "Staff", "access": "Welcome"},
    str=[("カウンセリング", "なりたいを、<br>先に聞きます。", "施術の前に、髪の悩みとなりたい雰囲気をお聞きします。<br>無理なおすすめはしません。", 2, "美容室の店内のイメージ写真"),
         ("技術", "お手入れしやすい、<br>カットを。", "毎日のスタイリングが楽になる形をご提案します。<br>伸びてきてもまとまりやすく。", 3, "美容室のイメージ写真"),
         ("空間", "ゆっくり座れる、<br>落ち着いた席。", "席の間隔を広めに。<br>お子様連れのご相談もお気軽に。", 4, "美容室の席のイメージ写真")])
add("barber", hero=13138476, photos=[30911662, 3654937, 30911662, 8218487, 13138476],
    alt="革の椅子が並ぶ理容室の店内のイメージ写真", eyebrow="BARBER MIYOSHI — CUT & SHAVE", tate="髪と髭を、ひと席で。",
    wm={"scene": "Barber", "menu": "Menu", "combo": "Combo", "access": "Welcome"},
    str=[("カット", "短い時間でも、<br>きちんと整う。", "仕事前でも立ち寄れるよう、時間に合わせて仕上げます。<br>メニューの所要時間の目安を明記しています。", 2, "理容道具のイメージ写真"),
         ("シェービング", "剃刀で、<br>きれいに整える。", "蒸しタオルと剃刀で、顔まわりをすっきりと。<br>肌の状態に合わせて加減します。", 3, "理容道具のイメージ写真"),
         ("空間", "男性が通いやすい、<br>落ち着いた店。", "予約なしの方もお待ちいただけます。<br>お子様のカットもご相談ください。", 4, "古い理容室のイメージ写真")])
add("nail", hero=6429663, photos=[5238012, 12653044, 3997386, 10609757, 6429663],
    alt="ネイルポリッシュと手元のイメージ写真", eyebrow="NAIL & EYE LUMI — NAIL & LASH", tate="指先から、気分をあげる。",
    wm={"scene": "Nail", "menu": "Menu", "sim": "Simulator", "access": "Welcome"},
    str=[("デザイン", "お好みを、<br>かたちにする。", "シンプルから華やかなアートまで。<br>イメージ写真をお持ちいただいても大丈夫です。", 2, "ネイルのイメージ写真"),
         ("衛生", "清潔な道具と、<br>ていねいな下準備。", "道具は施術ごとに消毒します。<br>爪と指先の状態を見てから始めます。", 3, "ネイルケアのイメージ写真"),
         ("持ち", "長持ちするよう、<br>爪を守る。", "爪への負担をできるだけ減らす方法をご提案します。<br>オフのご相談もどうぞ。", 4, "ネイルポリッシュを持つ手のイメージ写真")])
add("esthe", hero=208504, photos=[35884499, 1926811, 7795827, 374148, 208504],
    alt="タオルとキャンドルが並ぶエステルームのイメージ写真", eyebrow="PRIVATE ESTHETIC WAKA — SKIN & BODY", tate="ゆっくり、ととのう時間。",
    wm={"scene": "Esthe", "menu": "Menu", "nayami": "Care", "access": "Welcome"},
    str=[("個室", "完全個室で、<br>人目を気にせず。", "お着替えから施術まで、お一人の個室でお過ごしいただけます。", 2, "エステルームのイメージ写真"),
         ("カウンセリング", "肌と体の状態を、<br>先にお聞きします。", "無理な勧誘はいたしません。<br>お悩みに合うメニューをご案内します。", 3, "アロマのイメージ写真"),
         ("リラックス", "香りと温かさで、<br>ほっとする。", "タオルやお香もお好みで。<br>はじめての方も安心してお越しください。", 4, "バスタブとキャンドルのイメージ写真")])


def _swap(sec, imgs, alts):
    """セクション内の SVG イラストを順に写真へ。差し替えたら注記を写真用にする"""
    it = iter(zip(imgs, alts))
    def rep(m):
        try: s, a = next(it)
        except StopIteration: return m.group(0)
        return photo(s, a, 900, 600)
    new = re.sub(r'<svg[^>]*role="img"[^>]*>.*?</svg>', rep, sec, flags=re.S)
    if "<svg" not in new.replace('class="defs"', ""):
        new = new.replace("※イラストはイメージです", "※写真はイメージです")
    return new

def apply_sora(g, name):
    c = CONF[name]; G = g["G"]; C = G["colors"]
    G["hero_alt"] = c["alt"]
    if not G.get("ticker"): G["ticker"] = ["年末年始の営業日のお知らせ（表示例）", "季節のおすすめが始まりました（表示例）"]
    ph = c["photos"]
    secs = []
    for s in G["sections"]:
        if s and 'id="menu"' in s[:80]:
            s = _swap(s, [PX(ph[i]) for i in (2, 3, 4)], [c["str"][i - 2][4] for i in (2, 3, 4)] if False else ["イメージ写真"] * 3)
        elif s and 'id="work"' in s[:80]:
            s = _swap(s, [PX(ph[0])], [c["alt"]])
        secs.append(s)
    items = [(t, h, b, PX(ph[k], 700, 760), a) for t, h, b, k, a in c["str"]]
    secs.append(strengths("当店の強みは、<br>この3つです。", "派手なことはしません。代わりに、この3つを毎日続けています。", items))
    G["sections"] = restructure_any(secs)
    wm = {**c["wm"], "strengths": "Strengths", "seats": "Seats"}
    g["SORA"] = dict(eyebrow=c["eyebrow"], tate=c["tate"], wm=wm, dark=C["main"], card=C.get("paper", "#FFFDF8"), css=sora_css(C), dark_sections=[])
    g["IMAGES"] = [{"use": "トップ", "url": "img/hero-wide.webp, img/hero-tall.webp", "source": "Pexels", "page": f"https://www.pexels.com/photo/{c['hero']}/", "license": "Pexels License（商用利用可・クレジット不要）"}] + [
        {"use": f"写真{i+1}", "url": PX(p), "source": "Pexels", "page": f"https://www.pexels.com/photo/{p}/", "license": "Pexels License（商用利用可・クレジット不要）"} for i, p in enumerate(dict.fromkeys(ph))]
