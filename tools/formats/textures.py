#!/usr/bin/env python3
"""背景の質感（和紙・木目・クラフト紙・青海波・麻の葉）と、ちぎれた紙の縁（clip-path）を作る。

使い方:
  import sys; sys.path.insert(0, "<スキルのscripts>"); from textures import T
  T["washi"] / T["wood"] / T["kraft"] / T["seigaiha"] / T["asanoha"] … CSS の background に入れる url("data:…")
  T["torn1"]〜T["torn5"] … セクション上端をちぎれた紙にする clip-path: polygon(…)（margin-top:-26px と組み合わせる）
色は業種に合わせて feColorMatrix の値を変える。お手本: assets/samples/yakitori-yamatoya/index.html
"""
import random, urllib.parse, math
def uri(svg): return 'url("data:image/svg+xml,'+urllib.parse.quote(svg,safe=" =:/;,'")+'")'
T={}
T["washi"]=uri("<svg xmlns='http://www.w3.org/2000/svg' width='300' height='300'><filter id='a'><feTurbulence type='fractalNoise' baseFrequency='.85' numOctaves='2' seed='3'/><feColorMatrix values='0 0 0 0 .4 0 0 0 0 .32 0 0 0 0 .22 0 0 0 .09 0'/></filter><filter id='b'><feTurbulence type='fractalNoise' baseFrequency='.012 .09' numOctaves='3' seed='8'/><feColorMatrix values='0 0 0 0 .55 0 0 0 0 .45 0 0 0 0 .33 0 0 0 .5 -.18'/></filter><rect width='300' height='300' filter='url(#b)'/><rect width='300' height='300' filter='url(#a)'/></svg>")
T["wood"]=uri("<svg xmlns='http://www.w3.org/2000/svg' width='600' height='600'><filter id='w'><feTurbulence type='fractalNoise' baseFrequency='.004 .09' numOctaves='4' seed='11'/><feColorMatrix values='0 0 0 0 .08 0 0 0 0 .04 0 0 0 0 .02 0 0 0 1.1 -.35'/></filter><rect width='600' height='600' filter='url(#w)'/></svg>")
T["kraft"]=uri("<svg xmlns='http://www.w3.org/2000/svg' width='260' height='260'><filter id='a'><feTurbulence type='fractalNoise' baseFrequency='.7' numOctaves='3' seed='5'/><feColorMatrix values='0 0 0 0 .45 0 0 0 0 .32 0 0 0 0 .18 0 0 0 .14 0'/></filter><rect width='260' height='260' filter='url(#a)'/></svg>")
# seigaiha
sg="<svg xmlns='http://www.w3.org/2000/svg' width='80' height='40'><g fill='none' stroke='#fff' stroke-opacity='.10' stroke-width='1.2'>"
for cx,cy in [(0,40),(80,40),(40,20),(40,60),(0,0),(80,0)]:
    for r in (38,30,22,14,6): sg+=f"<circle cx='{cx}' cy='{cy}' r='{r}'/>"
T["seigaiha"]=uri(sg+"</g></svg>")
# asanoha (simplified hemp-leaf)
a="<svg xmlns='http://www.w3.org/2000/svg' width='60' height='104'><g stroke='#C9933A' stroke-opacity='.13' stroke-width='1' fill='none'>"
for (x1,y1,x2,y2) in [(0,0,30,52),(60,0,30,52),(0,104,30,52),(60,104,30,52),(30,0,30,104),(0,0,0,104),(60,0,60,104),(0,52,60,52),(0,0,30,17),(60,0,30,17),(0,104,30,87),(60,104,30,87),(0,52,30,35),(60,52,30,35),(0,52,30,69),(60,52,30,69)]:
    a+=f"<line x1='{x1}' y1='{y1}' x2='{x2}' y2='{y2}'/>"
T["asanoha"]=uri(a+"</g></svg>")
def torn(seed,amp=14,n=70):
    r=random.Random(seed);pts=[]
    for i in range(n+1):
        x=100*i/n; y=amp*0.5+r.uniform(-amp*.5,amp*.5)+ (r.random()<.15)*r.uniform(0,amp*.6)
        pts.append(f"{x:.2f}% {y:.1f}px")
    return "polygon("+",".join(pts)+",100% 100%,0% 100%)"
T["torn1"]=torn(1);T["torn2"]=torn(2);T["torn3"]=torn(3,18);T["torn4"]=torn(4);T["torn5"]=torn(5)
