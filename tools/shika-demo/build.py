#!/usr/bin/env python3
"""歯科デモ生成器（コーポレート型）。tools/sample-placeholders/corp/template.html をそのまま土台にし、
文言・写真だけを差し替える。同じキーが別の章で重複表示される所は、出現ごとに別文言を入れる。
共通の style / script は demo-lp/assets/corp-shared/ に外出しする（中身は原本と同一。DC料金計算・AIボットのscriptは除去）。
使い方: python build.py <店データ.json（店の配列）> <公開日>"""
import json,re,sys,html,random
from pathlib import Path
R=Path(__file__).resolve().parents[2];SP=R/'tools/sample-placeholders/corp'
TPL=(SP/'template.html').read_text(encoding='utf-8')
DEF={f['key']:f['default'] for f in json.loads((SP/'fields.json').read_text(encoding='utf-8'))['fields']}
PH={p['id']:p for p in json.loads((Path(__file__).parent/'photos.json').read_text(encoding='utf-8'))}
SH=R/'demo-lp/assets/corp-shared'
def shared():
    SH.mkdir(parents=True,exist_ok=True);t=TPL;n=0
    css=re.search(r'(?s)<style>(.*?)</style>',t);(SH/'corp-v1.css').write_text(css[1],encoding='utf-8',newline='\n')
    t=t.replace(css[0],'<link rel="stylesheet" href="../../assets/corp-shared/corp-v1.css">')
    def f(m):
        nonlocal n
        b=m[1]
        if 'var PLANS=' in b[:200] or 'AI chatbot config' in b[:200]: return ''
        b=b.replace('MISERU+ ','')
        if '{{' in b: return '<script>'+re.sub(r'/\*.*?\*/','',b,flags=re.S)+'</script>'
        n+=1;(SH/f'corp-v1-{n:02d}.js').write_text(b,encoding='utf-8',newline='\n');return f'<script src="../../assets/corp-shared/corp-v1-{n:02d}.js"></script>'
    t=re.sub(r'(?s)<script>(.*?)</script>',f,t)
    t=re.sub(r'(?s)<div class="cx-built".*?</div></div>','',t)  # DC側「標準装備」帯
    t=t.replace('<a href="https://miseru-plus-dc.com" target="_blank" rel="noopener">{{text_135}}</a>','<span>{{text_135}}</span>')
    t=t.replace('<title>','<meta name="robots" content="noindex,nofollow">\n<title>',1)
    return t
def spans(s,cls=''): return ''.join(f'<span{cls} style="--i:{i}">{html.escape(c)}</span>' for i,c in enumerate(s))
MENU=dict(i=('一般歯科','むし歯・詰め物'),y=('予防歯科','定期検診・クリーニング'),s=('小児歯科','お子さんの歯の健康'),k=('矯正歯科','歯並び・噛み合わせ'),g=('歯科口腔外科','親知らず・お口の外科'),
 d=('入れ歯','部分入れ歯・総入れ歯'),p=('歯周病治療','歯ぐきの腫れ・出血'),t=('訪問歯科','通院が難しい方へ'),h=('審美・ホワイトニング','歯の色・見た目'),
 K=('こどもの矯正','成長に合わせて'),N=('おとなの矯正','ライフスタイルに合わせて'),M=('マウスピース矯正','取り外しできる装置'),Y=('ワイヤー矯正','歯に固定する装置'),C=('歯のクリーニング','矯正中のお手入れ'),B=('歯科健診','お口の状態の確認'),X=('矯正相談','歯並びのお悩み'))
CARD=dict(i=['むし歯や詰め物の不具合など、日々の歯の困りごとを診ます。','brush tool'],y=['定期的な検診とクリーニングで、むし歯や歯周病の芽を早めに見つけます。','brush'],s=['乳歯から永久歯へ。成長に合わせてお子さんの歯を見守ります。','brush'],
 k=['歯並びと噛み合わせのお悩みを、年齢や暮らしに合わせてご相談いただけます。','ortho'],g=['親知らずやお口の中のけがなど、外科的な処置のご相談に応じます。','tool'],d=['噛み心地やお手入れのしやすさまで、入れ歯のお悩みをうかがいます。','model tool'],
 p=['歯ぐきの状態を確かめながら、続けやすいお手入れ方法もご案内します。','talk model'],t=['通院が難しい方のご自宅などでの診療について、ご相談ください。','talk'],h=['歯の色や形が気になる方へ、ご希望をうかがいながらご案内します。','brush model'],
 K=['あごの成長を見ながら、始める時期から一緒に考えます。','ortho'],N=['お仕事や暮らしに合わせて、装置の種類からご相談いただけます。','ortho'])
def hrs(w,label={}):  # 平日最頻の時間帯と曜日別
    from collections import OrderedDict
    fm=lambda v:'／'.join(re.sub(r'(^|(?<=〜))0','',x.replace('-','〜')) for x in v)
    c={};[c.setdefault(fm(w[d]),[]).append(d) for d in '月火水木金' if w[d]]
    if not c: c={fm(w[d]):[d] for d in '土日' if w[d]}
    main=max(c,key=lambda k:len(c[k]))
    g=OrderedDict();[g.setdefault(fm(w[d]),[]).append(d) for d in '月火水木金土日祝' if w[d]]
    detail='<br>'.join('・'.join(label.get(d,d) for d in ds)+' '+t for t,ds in g.items())
    cl=[d for d in '月火水木金土日祝' if not w[d]]
    return main,detail,cl
def build(s,tpl,date):
    rnd=random.Random(s['code']);n=s['name'];e=html.escape
    main,detail,cl=hrs(s['week'],s.get('daylabel',{}));closed=s.get('closed') or ('・'.join(cl) if cl else 'なし')
    menu=dict(MENU);card=dict(CARD)
    for c,x in s.get('menu',{}).items(): menu[c]=(x[0],x[1]);card[c]=[x[2],CARD[c][1]]
    used=set()
    def pick(cats,dark=False):
        P=[p for p in PH.values() if p['cat'] in cats.split() and p['id'] not in used]
        if not P: P=[p for p in PH.values() if p['cat'] in 'tool brush room model'.split() and p['id'] not in used]
        p=rnd.choice(sorted(P,key=lambda p:p['id']));used.add(p['id']);return p,f"../../assets/shika-stock/{p['id']}{'-dark' if dark else ''}.webp"
    hero=pick('room',True);m=s['m'];ortho='k' in m or 'K' in m
    c1=pick(card[m[0]][1]);c2=pick(card[m[1]][1])
    im2=pick('room',True);f1=pick('room',True);f2=pick('tool',True);f3=pick('talk room',True)
    g=[pick('wait'),pick('room'),pick('brush'),pick('ortho tool' if ortho else 'tool')]
    st=s['stats'];v=dict(DEF)
    seq={  # 出現ごとに別文言
     'text_015':[e(f"は、{s['town']}の{s['kind']}です。{s['p1']}。"),e(f"は、{s['lead2']}")],
     'text_040':[e(card[m[0]][0]),e(s['p1'])],'text_044':[e(card[m[1]][0]),e(s['p2'])],
     'text_064':[e(x[0]['cap']) for x in g],
     'hours_compact':[main.replace('／','<br>'),detail,main,main,main]}
    cv=dict(page_title=f"{n}｜{s['town']}の{s['kind']}",shop_initial=n[0],shop_name=e(n),text_001='診療案内',text_002='院内イメージ',text_003='診療内容',text_004='医院情報',
     phone_href='tel:'+re.sub(r'\D','',s['tel']),phone=s['tel'],text_005='ご予約・お問い合わせ',hero_image=hero[1],text_014=hero[0]['subject'],category=s['kind'],catch_copy=e(s['catch']),
     text_016='ご予約・ご相談はこちら',text_017='Hours',text_018='診療時間 ',text_020='休診日 '+s.get('closed_short',closed),closed_day=closed,
     text_023='DENTAL CLINIC • PREVENTION • CARE • SMILE • DENTAL CLINIC • PREVENTION • CARE • SMILE •',text_024='DENTAL',text_025='CARE',text_026='PREVENTION',text_027='SMILE',
     image_02=im2[1],text_029='数字で見る医院',text_030=st[0][0],char_012=st[0][1],text_031=st[0][2],text_032=st[1][0],char_013=st[1][1],text_033=st[1][2],text_034=st[2][0],char_014=st[2][1],text_035=st[2][2],
     text_036='Treatment',image_03=c1[1],text_037=c1[0]['subject'],text_038='Treatment 01',text_039=menu[m[0]][0],image_04=c2[1],text_041=c2[0]['subject'],text_042='Treatment 02',text_043=menu[m[1]][0],
     image_05=f1[1],image_06=f2[1],image_07=f3[1],text_046='大切にしていること',text_047=f1[0]['subject'],text_049=f2[0]['subject'],text_051=f3[0]['subject'],text_053=e(s['p3']),
     text_054='診療室のイメージ',text_055='院内のイメージ',text_056='Gallery',text_057='院内・診療のイメージ',text_061='院内・診療のイメージ（横にスワイプ・矢印で切り替え）',
     text_071='Menu',text_072='主な診療内容',text_105='',text_110='／',text_113='まずはお電話でご相談ください',text_093='診療時間・休診日',text_094='診療時間',text_095='休診日',text_096='受付終了',text_097=s['last'],
     text_098='Clinic',text_099='医院の詳細',text_100='医院名',address=e(s['addr']),access_note=e(s['access']),text_106='地図',text_107='ご契約後、Googleマップを表示します',text_109='アクセス ／ ',
     text_104='診療時間 ',text_114='お問い合わせフォーム（表示例）',text_119='メールアドレスをご記入ください',text_117='お名前をご記入ください',text_121='気になる症状やご希望の日時をご記入ください',
     text_128='',text_134='',text_135='このページは株式会社DCが制作したサンプルです',text_137='ご予約・お問い合わせ',hours=main)
    v.update(cv)
    for i,x in enumerate(g): v[f'image_{8+i:02d}']=x[1]
    for k,x,no in zip(('text_062','text_065','text_067','text_069'),g,range(1,5)): v[k]=x[0]['subject']
    for k,no in zip(('text_063','text_066','text_068','text_070'),range(1,5)): v[k]=f'Photo {no:02d}'
    for i,c in enumerate(m[2:6]): v[f'text_{73+2*i:03d}'],v[f'text_{74+2*i:03d}']=menu[c]
    for (q,a),(kq,ka) in zip(s['faq'],(('text_083','text_084'),('text_086','text_087'),('text_089','text_090'))): v[kq]=e(q);v[ka]=e(a)
    t=tpl
    # 1文字分割表示（キャッチ・フッター店名）は同じ作りのまま文字数だけ店名に合わせる
    c_=s['catch'];k=max(c_.find('、'),c_.find('。'))
    if '。' in c_[:-1]: k=c_.index('。')
    if 0<k<len(c_)-1: segs=[c_[:k+1],c_[k+1:]]
    else:  # 単語の途中で折れないよう、助詞などの後ろで中央に近い所を選ぶ
        B=[x.start() for x in re.finditer(r'(?<=[のにをるいでなはがもら])(?=[一-龥])',c_)]
        q=min(B,key=lambda x:abs(x-len(c_)/2)) if B else None
        segs=[c_[:q],c_[q:]] if q else [c_]
    o='';i=0
    for sg in segs:
        o+='<span class="cx-seg">'+''.join(f'<span class="cx-c" style="--i:{i+j}">{e(c)}</span>' for j,c in enumerate(sg))+'</span>';i+=len(sg)
    t,a=re.subn(r'(?s)(aria-label="\{\{catch_copy\}\}"><span aria-hidden="true">).*?(</span></h2>)',lambda x:x[1]+o+x[2],t);assert a==1
    t,a=re.subn(r'(?s)<p class="cx-ft-word"([^>]*)style="--cx-n:11">.*?</p>',lambda x:f'<p class="cx-ft-word"{x[1]}style="--cx-n:{max(len(n),7)}">{spans(n)}</p>',t);assert a==1
    cnt={}
    def rep(x):
        key=x[1]
        if key in seq: j=cnt.get(key,0);cnt[key]=j+1;return seq[key][j]
        return v[key]
    out=re.sub(r'\{\{(\w+)\}\}',rep,t)
    d=R/'demo-lp'/date/s['slug'];d.mkdir(parents=True,exist_ok=True)
    (d/'index.html').write_text(out,encoding='utf-8',newline='\n')
    keep={k:x for k,x in v.items() if '{{'+k+'}}' in t and k not in seq};keep.update({f'{k}__{i+1}':x for k,l in seq.items() for i,x in enumerate(l)})
    (d/'content.json').write_text(json.dumps(keep,ensure_ascii=False,indent=1),encoding='utf-8',newline='\n')
    (d/'place.json').write_text(json.dumps(dict(name=n,address=s['addr'],phone=s['tel'],hours=detail.replace('<br>',' ／ '),closed=closed,industry=s['kind'],features=[s['p1'],s['p2'],s['p3']],services=[menu[c][0] for c in m],
      sourceUrl=s['src'],official_url=s['hp'],sourceCheckedAt=date,existingWebsite=True,kata=dict(name='corp',label='コーポレート',reason='医療機関は信頼感と診療情報の分かりやすさが重要なため',sample_path='miseru-samples/corp-100000-photo.html'),
      images=[dict(file=f'shika-stock/{i}',source=f'https://www.pexels.com/photo/{i}/',license='Pexels License') for i in sorted(used)],info_unavailable={}),ensure_ascii=False,indent=1),encoding='utf-8',newline='\n')
    return d
if __name__=='__main__':
    tpl=shared()
    for s in json.loads(Path(sys.argv[1]).read_text(encoding='utf-8')): print(build(s,tpl,sys.argv[2]))
