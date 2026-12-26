"""Lowercase outlines for Dubnium. Coordinates in font units, positive y up."""


def draw(g, w):
    s = 60 + 76*w
    t = 25 + 29*w
    b = 77 + 4*w
    e = 50 - 5*w
    tail = 53 + 11*w
    thick = s + 5
    width = 508 + 48*w

    def foot(x, y=0, stem=s, left=e, right=e):
        # from the right stem edge back to the left
        a = x + stem
        return f"""L {a} {y+tail}
        Q {a} {y+t} {a+right} {y+t-3}
        L {a+right} {y} L {x-left} {y} L {x-left} {y+t-3}
        Q {x} {y+t} {x} {y+tail}"""

    def head(x, h, stem=s):
        return f"""L {x} {h-93}
        Q {x} {h-62} {x-54} {h-62}
        L {x-54} {h-42} L {x+stem-12} {h} L {x+stem} {h}"""

    def post(x=b, h=735, low=0):
        return f"M {x} {low+74} {head(x,h)} {foot(x,low)} Z"

    def bar(x, y, length, height=t):
        return f"M {x} {y} L {x} {y+height} L {x+length} {y+height} L {x+length} {y} Z"

    def dot(x, y=645, r=45+22*w):
        return f"""M {x-r} {y-5}
        C {x-r} {y+r*0.66} {x-r*0.43} {y+r} {x+5} {y+r}
        Q {x+r} {y+r} {x+r} {y+7}
        C {x+r} {y-r*0.61} {x+r*.44} {y-r} {x-5} {y-r}
        Q {x-r} {y-r} {x-r} {y-5} Z"""

    def oval(x, y, X, Y, h=thick, a=t):
        dx, dy = (X-x)/2, (Y-y)/2
        cx, cy = x+dx, y+dy
        return (f"""M {x} {cy-7}
         C {x} {cy+dy*.57} {cx-dx*.55} {Y} {cx+6} {Y}
         C {cx+dx*.59} {Y} {X} {cy+dy*.60} {X} {cy+8}
         C {X} {cy-dy*.55} {cx+dx*.55} {y} {cx-6} {y}
         C {cx-dx*.59} {y} {x} {cy-dy*.6} {x} {cy-7} Z""",
        f"""M {x+h} {cy+18}
         C {x+h} {cy-dy*.5} {cx-(dx-h)*.65} {y+a} {cx+9} {y+a}
         C {cx+(dx-h)*.67} {y+a} {X-h} {cy-dy*.61} {X-h} {cy-18}
         C {X-h} {cy+dy*.5} {cx+(dx-h)*.65} {Y-a} {cx-9} {Y-a}
         C {cx-(dx-h)*.67} {Y-a} {x+h} {cy+dy*.61} {x+h} {cy+18} Z""")

    def hook(x, y=-210):
        a = x+s
        return f"""L {a} {y+204}
        C {a} {y+76} {x+28} {y} {x-70} {y}
        Q {x-108} {y} {x-143} {y+20}
        L {x-117} {y+80+22*w}
        L {x-104} {y+80+22*w}
        Q {x-78} {y+t} {x-46} {y+t}
        Q {x} {y+t} {x} {y+143+38*w}"""

    iw = 2*b+s
    for c in 'ıi':
        g(c, iw, post(h=490), *([dot(iw/2)] if c=='i' else []))
    g('l',iw,post())
    for c in 'ȷj':
        g(c, iw+6, f"M {b+6} 120 {head(b+6,490)} {hook(b+6)} Z",
          *([dot(iw/2+6)] if c=='j' else []))
    g('ł',iw+20,post(b+10),f"M 9 293 L 9 {293+t+8} L {iw+13} {423+t+8} L {iw+13} 423 Z")

    # Arches
    space = 258-69*w
    def arch(l, r, end='foot'):
        mid = (l+r+s)/2
        endpath = hook(r) if end=='hook' else foot(r)
        return f"""M {l-8} 378
        Q {mid-38} 491 {mid+28} 491
        C {r+s-35} 491 {r+s} 424 {r+s} 328
        {endpath}
        L {r} 314 C {r} {420-10*w} {mid+54} {449-20*w} {mid-1} {449-20*w}
        Q {mid-55} {449-20*w} {l-8} {336-19*w} Z"""
    r = b+s+space
    for c in 'nhŋħ':
        g(c, r+s+b, post(h=490 if c in 'nŋ' else 735),
          arch(b+s,r,'hook' if c=='ŋ' else 'foot'),
          *([bar(14,575,b+s+77,t+4)] if c=='ħ' else []))
    r1 = r-16
    r2 = 2*r1-b
    g('m', r2+s+b, post(h=490),arch(b+s,r1),arch(r1+s,r2))
    x = b+s
    g('r', x+225,post(h=490),f"""M {x-8} 353
    Q {x+66} 491 {x+141} 491 Q {x+183} 491 {x+206} 462
    L {x+172} {385-28*w} L {x+158} {385-28*w}
    Q {x+103} {464-25*w} {x+52} {381-24*w}
    Q {x+16} {333-30*w} {x-8} {261-26*w} Z""")
    a = 70
    y = r+s
    g('u', y+b, f"""M {a} 192 {head(a,480)}
    L {a+s} 171 C {a+s} 68 {a+s+48} {31+20*w} {a+s+112} {31+20*w}
    Q {r-56} {31+20*w} {r+6} {138+10*w}
    L {r+6} 100 Q {r-81} -11 {a+s+72} -11
    C {a+55} -11 {a} 42 {a} 166 Z""",
    f"""M {r} 130 {head(r,480)} L {y} 100
    Q {y} 55 {y+51} 56 L {y+51} 35 L {r+14} -7 L {r} -7 Z""")

    o = oval(38,-11,width-38,491)
    g('o',width,*o)
    g('ø',width,*o,f"M 53 -56 L {width-88-t} 534 L {width-54} 534 L {88+t} -56 Z")

    def rightbowl(x, X):
        m = (x+X)/2
        return f"""M {x-9} 385
        Q {m-57} 491 {m+5} 491
        C {X-68} 491 {X} 388 {X} 261
        C {X} 86 {m+81} -11 {m-32} -11
        Q {x+29} -11 {x-9} 28
        L {x-9} {87+26*w}
        Q {x+42} {t-11} {m-20} {t-11}
        C {X-thick-43} {t-11} {X-thick} 131 {X-thick} 236
        C {X-thick} 392 {m+43} {450-20*w} {m-28} {450-20*w}
        Q {x+53} {450-20*w} {x-9} {341-20*w} Z"""
    W = width+24
    g('p',W,post(h=490, low=-205),rightbowl(b+s,W-37))
    g('þ',W,post(low=-205),rightbowl(b+s,W-37))
    g('b',W,f"""M {b} 15 {head(b,735)}
    L {b+s} 25 L {b+16} -7 L {b} -7 Z""",rightbowl(b+s,W-37))
    l = W-b-s
    m = (38+l)/2
    bowl = f"""M {l+9} 102
    Q {m+61} -11 {m-5} -11
    C 105 -11 38 87 38 217
    C 38 391 {m-81} 491 {m+32} 491
    Q {l-31} 491 {l+9} 455
    L {l+9} {394-20*w}
    Q {l-38} {491-t} {m+20} {491-t}
    C {38+thick+43} {491-t} {38+thick} 351 {38+thick} 243
    C {38+thick} 88 {m-43} {30+20*w} {m+28} {30+20*w}
    Q {l-53} {30+20*w} {l+9} {146+20*w} Z"""
    for c in 'dđ':
        g(c,W,bowl,f"""M {l} -7 {head(l,735)}
        L {l+s} 95 Q {l+s} 53 {l+s+54} 54
        L {l+s+54} 34 L {l+13} -7 Z""", *([bar(l-81,575,s+145,t+4)] if c=='đ' else []))
    g('q',W,bowl,f"M {l} -110 L {l} 455 L {l+s-12} 491 L {l+s} 491 {foot(l,-205)} Z")
    g('ð',width,*oval(38,-11,width-38,458),
      f"""M {width-38} 216 Q {width-38-thick} 221 {width-38-thick} 235
      C {width-38-thick} 437 264 620 120 708
      L 138 735 C 338 657 {width-38} 445 {width-38} 216 Z""",
      f"M 120 510 L 109 {510+t} L 388 {663+t} L 400 663 Z")

    def cform():
        X=430+38*w
        return f"""M {X} {107+20*w}
        Q {X-60} -11 {232+25*w} -11
        C 119 -11 38 82 38 222
        C 38 375 136 491 {266+25*w} 491
        Q {X-55} 491 {X-10} 443
        L {X-39} {360-29*w} L {X-55} {360-29*w}
        Q {X-112} {491-t} {245+18*w} {491-t}
        C {152+82*w} {491-t} {38+thick} 361 {38+thick} 260
        C {38+thick} 133 {165+74*w} {44+24*w} {269+30*w} {44+24*w}
        Q {X-86} {44+24*w} {X-20} {124+31*w} Z"""
    g('c',458+38*w,cform())

    def eform(x):
        X=x+389+56*w
        m=x+191+26*w
        return (f"""M {X+4} {104+28*w} Q {X-57} -11 {m+4} -11
        C {x+83} -11 {x} 84 {x} 229
        C {x} 380 {x+95} 491 {m+19} 491
        Q {X} 491 {X} 274 L {X-6} 263
        L {x+thick-1} 259
        C {x+thick-3} 128 {m-59+40*w} {43+28*w} {m+44} {43+28*w}
        Q {X-82} {43+28*w} {X-16} {121+34*w} Z""",
        f"""M {x+thick} {259+t+4} L {X-thick} {266+t+4}
        Q {X-thick} {491-t} {m+4} {491-t}
        Q {x+thick+19} {491-t} {x+thick} {259+t+4} Z""")
    g('e',461+56*w,*eform(38))
    g('œ',width+340+22*w,*oval(38,-11,width-54,491),*eform(width-54-thick))

    def aform(r, lig=False):
        m=(r+s+36)/2
        end=(f"L {r+s} 220 Q {r+s} 102 {r+s+44} 66 L {r+s-7} 47 L {r} 100" if lig else
             f"""L {r+s} 110 Q {r+s} {15+25*w} {r+s+69} {76+24*w}
             L {r+s+81} {56+24*w} Q {r+s+43} -8 {r+s-12} -8 Q {r+9} -8 {r} 84""")
        return (f"""M 68 415 Q {m-60} 491 {m+30} 491
        C {r+s-38} 491 {r+s} 441 {r+s} 315
        {end}
        L {r} 318 Q {r} {491-t-8} {m+4} {491-t-8}
        Q {m-59} {491-t-8} {126+19*w} {343-22*w} L {111+19*w} {343-22*w} Z""",
        f"""M {r+9} 100 Q {m+14} -11 {m-52} -11
        C 81 -11 36 42 36 110
        C 36 192 {m-106} 225 {r+9} 298
        L {r+9} {298-t-8}
        C {m-23+35*w} 204 {36+s} 186 {36+s} 127
        Q {36+s} {32+22*w} {m-8+14*w} {32+22*w}
        Q {m+38} {32+22*w} {r+9} {141+23*w} Z""")
    g('a',462+49*w,*aform(298-27*w))
    g('æ',722+36*w,*aform(290-20*w,True),*eform(290-20*w))

    x = 107
    def ftop(x, y=735):
        a=x+s
        return f"""L {x} 497 C {x} 657 {x+94} {y} {x+171+43*w} {y}
        Q {x+212+43*w} {y} {x+246+43*w} {y-29}
        L {x+211+43*w} {y-109-24*w} L {x+193+43*w} {y-109-24*w}
        Q {x+151+43*w} {y-t} {x+142+31*w} {y-t}
        Q {a} {y-t} {a} 509"""
    g('ſ',343+66*w,f"M {x} 114 {ftop(x)} {foot(x)} Z",bar(23,480-t-7,x-22,t+7))
    g('f',354+66*w,f"M {x} 114 {ftop(x)} {foot(x,right=80)} Z",bar(23,480-t-7,273+34*w,t+7))
    a=x+s
    t_path=f"""M {x} 129 L {x} {480-t-7} L 24 {480-t-7} L 24 466
    Q {x} 520 {a-19} 620 L {a} 620 L {a} 480
    L {a+132} 480 L {a+125} {480-t-7} L {a} {480-t-7}
    L {a} 150 Q {a} {2+46*w} {a+137} {97+26*w}
    L {a+150} {78+26*w} Q {a+94} -11 {a+27} -11 Q {x} -11 {x} 129 Z"""
    g('t',323+76*w,t_path)
    g('ŧ',323+76*w,t_path,bar(35,262,226+63*w))
    X=373+53*w
    m=207+24*w
    g('s',X+36,f"""M 47 23 L 40 {157+19*w} L {40+t} {157+19*w}
    Q {101+47*w} {t-11} {m+5} {t-11}
    Q {X-s+10} {t-11} {X-s+10} 107
    C {X-s+10} {225-18*w} 49 {172-50*w} 49 346
    Q 49 491 {m+14} 491 Q {X-81} 491 {X-20} 464
    L {X-16} {346-11*w} L {X-16-t} {346-11*w}
    Q {X-67-36*w} {491-t} {m+4} {491-t}
    Q {39+s} {491-t} {39+s} 376
    C {39+s} {269+38*w} {X} {312+40*w} {X} 145
    Q {X} -11 {m-10} -11 Q 108 -11 47 23 Z""")
    # Linked lower loop
    R=449+62*w
    m=228+28*w
    g('g',R+34,*oval(54,156,402+56*w,491,thick-9*w,t-2),
       f"M {m+63} 461 L {R+15} {480+4*w} L {R+10} {434-20*w} L {m+114} {433-20*w} Z",
       f"""M 159 197 L 181 178 Q {71+47*w} {76+31*w} {m-40} {76+31*w}
       L {R-165} {76+31*w} Q {R} {76+31*w} {R} -41
       C {R} -155 {R-129} -218 {m-28} -218
       Q 26 -218 26 -112 Q 26 -54 {116+18*w} {20-18*w}
       Q 57 {34-24*w} 57 97 Q 57 131 159 197 Z""",
       f"""M {165+33*w} {14-26*w} Q {26+s} -41 {26+s} -95
       Q {26+s} {-218+t} {m+6} {-218+t}
       Q {R-s+13} {-218+t} {R-s+13} -85
       Q {R-s+13} {14-26*w} {R-173} {14-26*w}
       Z""")
    g('ß',538+84*w,f"""M 82 119 L 82 493 Q 82 735 {269+37*w} 735
    Q {453+69*w} 735 {453+69*w} 596 Q {453+69*w} 506 {320+55*w} 421
    C {295+62*w} 376 {495+84*w} 300 {495+84*w} 160
    Q {495+84*w} -11 {332+80*w} -11
    Q {266+80*w} -11 {215+80*w} 19 L {238+80*w} {99+25*w} L {252+80*w} {99+25*w}
    Q {300+81*w} {t-11} {346+80*w} {t-11}
    Q {495+84*w-s} {t-11} {495+84*w-s} 120
    C {495+84*w-s} 244 {229+74*w} 304 {229+74*w} 395
    C {229+74*w} 443 {453+69*w-s} 473 {453+69*w-s} 598
    Q {453+69*w-s} {735-t} {266+41*w} {735-t}
    Q {82+s} {735-t} {82+s} 516 {foot(82)} Z""")

    def top(x,k):
        return f"""M {x+17} 414 Q {x+6} {480-t} {x-39} {480-t+2}
        L {x-39} 480 L {x+k+60} 480 L {x+k+60} {480-t+2}
        Q {x+k-3} {480-t} {x+k+17} 414"""
    def vee(x, y, z, base=-8):
        d=s+5
        v=t+7
        return (f"""{top(x,d)} L {y+0.41*d} {base+90+55*w} L {y+0.15*d} {base}
        L {y-0.34*d} {base} Z""",
        f"""M {y+0.15*d-v} {base+5} L {z-18} 414 Q {z-1} {480-t} {z-61} {480-t+2}
        L {z-61} 480 L {z+v+43} 480 L {z+v+43} {480-t+2}
        Q {z+v+2} {480-t} {z+v-18} 414 L {y+0.15*d} {base} Z""")
    d=s+5
    v=t+7
    z=401+40*w
    y=242+47*w
    g('v',z+v+65,*vee(48,y,z))
    g('y',z+v+65,*vee(48,y,z,5),
      f"""M {y-3-16*w} 63 L {y+29+8*w} 56 L {y-12+6*w} -65
      Q {y-67} -210 103 -210 Q 59 -210 34 -191 L 68 {-116+16*w}
      L 82 {-116+16*w} Q {y-99} -202 {y-46-16*w} -52 Z""")
    g('w',734+110*w,*vee(47,215+47*w,343+29*w),*vee(326+28*w,491+74*w,632+73*w))
    W=487+83*w
    g('x',W,f"""{top(52,d)} L {W-89} 59 Q {W-66} {t} {W-15} {t-2}
      L {W-15} 0 L {W-d-128} 0 L {W-d-128} {t-2}
      Q {W-d-67} {t} {W-d-91} 59 Z""",
      f"""M 88 62 L {W-120} 408 Q {W-87} {480-t} {W-171} {480-t}
      L {W-171} 480 L {W-21} 480 L {W-21} {480-t}
      Q {W-59} {480-t} {W-130+v} 396 L {91+v} 64
      Q {58+v} {t} {122+v} {t} L {122+v} 0 L 18 0 L 18 {t}
      Q 61 {t} 88 62 Z""")
    W=444+68*w
    g('z',W,f"""M 34 19 L {W-30-d} {480-t-3} L 186 {480-t-3}
      Q {88+17*w} {480-t-3} {70+28*w} {335-20*w} L 46 {335-20*w} L 56 480
      L {W-35} 480 L {W-35} 460 L {26+d} {t+3}
      L {W-181} {t+3} Q {W-78-18*w} {t+3} {W-55-25*w} {154+15*w}
      L {W-31} {154+15*w} L {W-46} 0 L 34 0 Z""")

    W=507+103*w
    g('k',W,post(),f"""M {b+s-13} 216 L {W-190} 399
    Q {W-136} {480-t} {W-221} {480-t} L {W-221} 480
    L {W-39} 480 L {W-39} {480-t}
    Q {W-100} {480-t} {W-153+28*w} 397 L {b+s-13} {216-t-18} Z""",
      f"""M {b+s+37-30*w} {250-43*w} L {b+s+79+14*w} {291+17*w}
      L {W-88} 61 Q {W-56} {t} {W-6} {t-2} L {W-6} 0
      L {W-d-143} 0 L {W-d-143} {t-2}
      Q {W-d-69} {t} {W-d-104} 66 Z""")
