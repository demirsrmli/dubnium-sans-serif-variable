"""Hooked letters and open vowels for Hausa, Fula and Manding orthographies."""
def draw(g,w,base):
    s=60+76*w
    h=25+29*w
    b=77+4*w
    def move(p,dx=0,dy=0,scale=1):
        result=[]
        i=0
        for tok in p.split():
            if tok.isalpha():result.append(tok)
            else:
                result.append(str(float(tok)*scale+(dx if i%2==0 else dy)))
                i+=1
        return ' '.join(result)
    def hook(x,t,H=735):
        r=x+t
        X=r+147+8*w
        return f"""M {x} {H-186}
        Q {x} {H} {r+62} {H}
        Q {X-30} {H} {X} {H-24}
        L {X-26} {H-92-19*w} L {X-42} {H-92-19*w}
        Q {X-75} {H-h} {r+49} {H-h}
        Q {r} {H-h} {r} {H-145}
        L {r} {H-186} Z"""
    # Round capitals have a left-facing crook.
    for c,z in [('B','Ɓ'),('D','Ɗ')]:
        a,p=base[c]
        x=201+8*w
        g(z,a+x-100,*(move(i,x-100) for i in p),
          f"""M 22 544 Q 44 700 {x+4} 700 L {x+20} 700 L {x+20} {700-h-14}
          Q {x-85} {700-h-14} {96+19*w} {535-17*w} L 22 544 Z""")
    a,p=base['K']
    t=64+80*w
    g('Ƙ',a, f"""M 100 68 L 100 550 L {100+t} 550 L {100+t} 68
        Q {100+t} 24 {162+t} 21 L {162+t} 0 L 38 0 L 38 21 Q 100 24 100 68 Z""",
        hook(100,t,712),*p[1:])
    for c,z in [('b','ɓ'),('d','ɗ'),('k','ƙ')]:
        a,p=base[c]
        x=a-b-s if c=='d' else b
        if c=='b':foot=f'L {x+s} 26 L {x+12} -7 L {x} -7'
        elif c=='d':foot=f'L {x+s} 95 Q {x+s} 53 {x+s+54} 54 L {x+s+54} 34 L {x+13} -7 L {x} -7'
        else:foot=f'L {x+s} 63 Q {x+s} 25 {x+s+49} 22 L {x+s+49} 0 L {x-49} 0 L {x-49} 22 Q {x} 25 {x} 63'
        g(z,a+(65 if c=='d' else 0),f'M {x} 124 L {x} 567 L {x+s} 567 {foot} Z',
          hook(x,s),*(p[:1] if c=='d' else p[1:]))
    for c,z,X,H in [('Y','Ƴ',530+100*w,700),('y','ƴ',401+40*w,480)]:
        a,p=base[c]
        g(z,a+87,*(p[:1]+p[2:] if c=='Y' else p),
          f"""M {X-32} {H-75} Q {X+16} {H+19} {X+99} {H+19}
          Q {X+133} {H+19} {X+149} {H-6}
          L {X+122} {H-83-17*w} L {X+105} {H-83-17*w}
          Q {X+46} {H-18} {X+h-26} {H-106} Z""")
    for c,z,H in [('C','Ɔ',700),('c','ɔ',480)]:
        a,p=base[c]
        g(z,a,*(move(path,a,H,-1) for path in p))
    # Epsilon. The upper and lower arcs meet in a horizontal wedge.
    for c,q in [('Ɛ',1),('ɛ',.694)]:
        r=543+70*w
        m=297+40*w
        k=t if c=='Ɛ' else s*1.34
        hair=h if c=='Ɛ' else h*1.36
        p=f"""M {r-19} 659 L {r-22} 501 L {r-50} 498
        Q {r-94} {712-hair} {m+3} {712-hair}
        Q {64+k} {712-hair} {64+k} 542
        Q {64+k} {367+hair/2} {m+3} {367+hair/2}
        L {m+78} {367+hair/2} L {m+73} {367-hair/2} L {m-2} {367-hair/2}
        Q {40+k} {367-hair/2} {40+k} 197
        Q {40+k} {-12+hair} {m} {-12+hair}
        Q {r-90} {-12+hair} {r-23} 189 L {r+5} 181 L {r-4} 38
        Q {r-102} -12 {m-6} -12 Q 40 -12 40 183 Q 40 325 {201+49*w} 366
        Q 64 399 64 535 Q 64 712 {m+7} 712 Q {r-78} 712 {r-19} 659 Z"""
        g(c,(r+54)*q,move(p,scale=q))
    for c,z,x,t in [('n','ɲ',b,s),('N','Ɲ',100,h+8)]:
        a,p=base[c]
        shift=56 if c=='n' else 37
        y=490 if c=='n' else 700
        g(z,a+shift,f"""M {x+shift} -61 L {x+shift} {y-70}
            Q {x+shift} {y-35} {x+shift-54} {y-32}
            L {x+shift-54} {y-15} L {x+shift+t} {y}
            L {x+shift+t} -28 Q {x+shift+t} -210 60 -210
            Q 14 -210 -9 -184 L 17 {-117+18*w} L 32 {-117+18*w}
            Q 116 {-241+h} {x+shift} -61 Z""",*(move(i,shift) for i in p[1:]))
