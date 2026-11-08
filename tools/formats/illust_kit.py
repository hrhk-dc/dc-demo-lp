#!/usr/bin/env python3
"""手描き風イラストの部品（SVG <symbol>）を作るキット。

使い方: python3 scripts/illust_kit.py  → カレントに defs.svg を出力
  defs.svg の中身を、ページ先頭の <svg class="defs" aria-hidden="true"><defs>…</defs></svg> に入れ、
  各イラストは <svg role="img" aria-label="〇〇のイメージイラスト"><use href="#sk-kashira"/></svg> のように組み立てる。

- blob()  … 少しゆがんだ有機的な形（肉・野菜・パン・花びら等）を作る。seed を変えると形が変わる。
- グラデーション（焼き色・ツヤ）、焦げ目、ハイライト、filter#rough（線のゆらぎ）で手描きの質感を出す。
- 下の焼き鳥・もつ煮・提灯・ジョッキ・焼き台・皿は「和食・居酒屋（焼鳥）」用の例。
  他業種は blob() と同じ考え方で部品を足す（例：パン=焼き色のグラデ＋クープ線、ラーメン=丼＋麺の波線＋チャーシュー、
  美容室=ハサミ・コーム・ボトル、工務店=工具・家の線画）。部品は <symbol> にして使い回す。
"""
import math, random
def blob(cx,cy,rx,ry,n=9,jit=.13,seed=1,rot=0,spiky=0):
    r=random.Random(seed); pts=[]
    for i in range(n):
        a=2*math.pi*i/n
        k=1+r.uniform(-jit,jit)+(spiky if i%2 else -spiky)
        x=rx*k*math.cos(a); y=ry*k*math.sin(a)
        ca,sa=math.cos(rot),math.sin(rot)
        pts.append((cx+x*ca-y*sa, cy+x*sa+y*ca))
    d=f"M{pts[0][0]:.1f} {pts[0][1]:.1f}"
    for i in range(n):
        p0,p1,p2,p3=pts[i-1],pts[i],pts[(i+1)%n],pts[(i+2)%n]
        c1=(p1[0]+(p2[0]-p0[0])/6,p1[1]+(p2[1]-p0[1])/6)
        c2=(p2[0]-(p3[0]-p1[0])/6,p2[1]-(p3[1]-p1[1])/6)
        d+=f"C{c1[0]:.1f} {c1[1]:.1f} {c2[0]:.1f} {c2[1]:.1f} {p2[0]:.1f} {p2[1]:.1f}"
    return d+"Z"

STICK='<path d="M30.5 6 32 0 33.5 6V236h-3z" fill="url(#gStick)"/>'
def skewer(id,grad,ys,rx,ry,seed,extra=None,spiky=0,n=9,hl=.28):
    s=[f'<symbol id="{id}" viewBox="0 0 64 240">',STICK]
    for i,y in enumerate(ys):
        sd=seed*10+i
        r=random.Random(sd); rot=r.uniform(-.25,.25)
        s.append(f'<path d="{blob(32,y,rx,ry,n,.14,sd,rot,spiky)}" fill="url(#{grad})"/>')
        # char marks
        for j in range(2):
            cx=32+r.uniform(-rx*.5,rx*.5); cy=y+r.uniform(-ry*.4,ry*.4)
            s.append(f'<path d="{blob(cx,cy,r.uniform(2.5,5),r.uniform(1.2,2.2),6,.3,sd*7+j,r.uniform(0,3))}" fill="#2a120a" opacity=".45"/>')
        s.append(f'<ellipse cx="{32-rx*.35:.1f}" cy="{y-ry*.4:.1f}" rx="{rx*.32:.1f}" ry="{ry*.18:.1f}" fill="#fff" opacity="{hl}" transform="rotate(-18 {32-rx*.35:.1f} {y-ry*.4:.1f})"/>')
        if extra: s.append(extra(y,sd))
    s.append('</symbol>'); return "".join(s)

def nank(y,sd):
    r=random.Random(sd+99); return "".join(f'<path d="{blob(32+r.uniform(-8,8),y+r.uniform(-4,4),r.uniform(3,5),r.uniform(2,3.5),6,.3,sd*3+k)}" fill="#F6EBD6"/>' for k in range(2))
def shiro(y,sd):
    return f'<path d="M14 {y-3}q4 -6 8 0t8 0t8 0t8 0t8 0" stroke="#9a5a2c" stroke-width="1.6" fill="none" opacity=".6"/>'
def tan(y,sd):
    return f'<path d="M12 {y+2}q20 6 40 0" stroke="#7a3c1e" stroke-width="1.4" fill="none" opacity=".5"/>'

defs=[]
defs.append('''<linearGradient id="gStick" x1="0" x2="0" y1="0" y2="1"><stop offset="0" stop-color="#E9CF9E"/><stop offset="1" stop-color="#B98B52"/></linearGradient>
<radialGradient id="gK" cx=".42" cy=".38" r=".7"><stop offset="0" stop-color="#D98A48"/><stop offset=".6" stop-color="#A9592A"/><stop offset="1" stop-color="#6E3016"/></radialGradient>
<radialGradient id="gT" cx=".42" cy=".38" r=".7"><stop offset="0" stop-color="#E7B48C"/><stop offset=".65" stop-color="#C27C52"/><stop offset="1" stop-color="#8C4A28"/></radialGradient>
<radialGradient id="gN" cx=".42" cy=".38" r=".7"><stop offset="0" stop-color="#EFC793"/><stop offset=".65" stop-color="#CC925A"/><stop offset="1" stop-color="#94592C"/></radialGradient>
<radialGradient id="gL" cx=".4" cy=".35" r=".75"><stop offset="0" stop-color="#9C3A2A"/><stop offset=".6" stop-color="#5E1B13"/><stop offset="1" stop-color="#2F0B07"/></radialGradient>
<radialGradient id="gS" cx=".42" cy=".38" r=".7"><stop offset="0" stop-color="#F6DDB4"/><stop offset=".6" stop-color="#DDA868"/><stop offset="1" stop-color="#A9693A"/></radialGradient>
<radialGradient id="gEmber" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#FFD27A"/><stop offset=".45" stop-color="#F06A2A"/><stop offset="1" stop-color="#5A170C"/></radialGradient>
<linearGradient id="gSteel" x1="0" x2="0" y1="0" y2="1"><stop offset="0" stop-color="#3A3330"/><stop offset="1" stop-color="#141110"/></linearGradient>
<radialGradient id="gBowl" cx=".5" cy=".2" r=".9"><stop offset="0" stop-color="#4A3A33"/><stop offset="1" stop-color="#120D0B"/></radialGradient>
<radialGradient id="gBroth" cx=".45" cy=".4" r=".7"><stop offset="0" stop-color="#B8723A"/><stop offset="1" stop-color="#5E2C12"/></radialGradient>
<radialGradient id="gLan" cx=".4" cy=".4" r=".75"><stop offset="0" stop-color="#F2643F"/><stop offset=".7" stop-color="#C8321F"/><stop offset="1" stop-color="#7E1A10"/></radialGradient>
<linearGradient id="gBeer" x1="0" x2="1"><stop offset="0" stop-color="#E9A321"/><stop offset=".5" stop-color="#F7C548"/><stop offset="1" stop-color="#D68D14"/></linearGradient>
<radialGradient id="gPlate" cx=".45" cy=".35" r=".7"><stop offset="0" stop-color="#FFFFFF"/><stop offset="1" stop-color="#E4DCCF"/></radialGradient>
<filter id="rough"><feTurbulence type="fractalNoise" baseFrequency=".035" numOctaves="2" seed="4"/><feDisplacementMap in="SourceGraphic" scale="2.2"/></filter>''')
defs.append(skewer("sk-kashira","gK",[44,82,120,158],21,16,1))
defs.append(skewer("sk-tan","gT",[40,70,100,130,160],24,11,2,tan))
defs.append(skewer("sk-nankotsu","gN",[40,70,100,130,160],15,12,3,nank))
defs.append(skewer("sk-reba","gL",[44,82,120,158],21,15,4,hl=.4))
defs.append(skewer("sk-shiro","gS",[40,72,104,136,168],22,13,5,shiro,spiky=.12,n=14))
# grill
defs.append('''<symbol id="grill" viewBox="0 0 300 120"><path d="M8 34h284l-12 80H20z" fill="url(#gSteel)"/><rect x="0" y="26" width="300" height="12" rx="3" fill="#4a403b"/>'''+
 "".join(f'<circle cx="{30+i*30}" cy="58" r="{13+(i%3)}" fill="url(#gEmber)"/>' for i in range(9))+
 '''<rect x="14" y="44" width="272" height="34" fill="#F06A2A" opacity=".18"/><path d="M28 96h244" stroke="#2a2522" stroke-width="3"/></symbol>''')
# lantern
defs.append('''<symbol id="chochin" viewBox="0 0 90 170"><path d="M45 0v14" stroke="#3a2a20" stroke-width="2"/><rect x="22" y="12" width="46" height="12" rx="2" fill="#1E1A17"/><path d="M45 22c-34 0-42 30-42 62s8 62 42 62 42-30 42-62-8-62-42-62z" fill="url(#gLan)"/>'''+
 "".join(f'<path d="M6 {40+i*14}q39 6 78 0" stroke="#7E1A10" stroke-width="1.1" fill="none" opacity=".55"/>' for i in range(7))+
 '''<text x="45" y="52" font-family="Yuji Boku,serif" font-size="22" fill="#FFF6E8" writing-mode="tb" text-anchor="start" style="writing-mode:vertical-rl">やきとん</text><rect x="22" y="144" width="46" height="12" rx="2" fill="#1E1A17"/><path d="M45 156v12" stroke="#1E1A17" stroke-width="3"/></symbol>''')
# beer
defs.append('''<symbol id="beer" viewBox="0 0 90 130"><path d="M66 46h10c10 0 12 8 12 18v16c0 10-4 16-12 16H66" fill="none" stroke="#E8E1D4" stroke-width="7"/><path d="M8 30h60l-4 94H12z" fill="url(#gBeer)"/><path d="M8 30h60l-.6 10H8.6z" fill="#fff" opacity=".3"/>'''+
 "".join(f'<circle cx="{c[0]}" cy="{c[1]}" r="{c[2]}" fill="#FFF8E6"/>' for c in [(14,26,10),(28,20,12),(44,22,12),(58,26,10),(36,30,10),(20,32,8),(52,32,8)])+
 '''<path d="M18 50v60M30 60v40" stroke="#fff" stroke-width="3" opacity=".35" stroke-linecap="round"/></symbol>''')
# motsuni bowl
def motsu():
    r=random.Random(77); s=[]
    for k in range(9):
        x=r.uniform(56,144); y=r.uniform(50,74)
        s.append(f'<path d="{blob(x,y,r.uniform(9,13),r.uniform(5,7),10,.18,300+k,r.uniform(0,3),.1)}" fill="url(#gS)"/>')
    for k in range(4):
        x=r.uniform(62,138); y=r.uniform(52,72)
        s.append(f'<rect x="{x:.0f}" y="{y:.0f}" width="11" height="9" rx="2" fill="#E9C9A0" opacity=".9" transform="rotate({r.uniform(-20,20):.0f} {x:.0f} {y:.0f})"/>')
    for k in range(12):
        x=r.uniform(60,140); y=r.uniform(48,76)
        s.append(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="3.2" fill="#5F9A3E"/><circle cx="{x:.0f}" cy="{y:.0f}" r="1.4" fill="#C8E09A"/>')
    return "".join(s)
defs.append('<symbol id="motsuni" viewBox="0 0 200 140"><ellipse cx="100" cy="124" rx="74" ry="10" fill="#000" opacity=".18"/><path d="M18 60c0 40 36 64 82 64s82-24 82-64z" fill="url(#gBowl)"/><ellipse cx="100" cy="60" rx="82" ry="28" fill="#2A211D"/><ellipse cx="100" cy="62" rx="70" ry="22" fill="url(#gBroth)"/>'+motsu()+'<path d="M38 70c10 16 30 26 50 30" stroke="#fff" stroke-width="3" opacity=".12" fill="none"/></symbol>')
# plate with fanned skewers
defs.append('''<symbol id="plate" viewBox="0 0 200 200"><ellipse cx="104" cy="108" rx="92" ry="88" fill="#000" opacity=".15"/><circle cx="100" cy="100" r="92" fill="url(#gPlate)"/><circle cx="100" cy="100" r="72" fill="none" stroke="#D8CCB8" stroke-width="2"/></symbol>''')
if __name__ == "__main__":
    open("defs.svg","w").write("".join(defs))
    print(len("".join(defs)))
