"""Dubnium. Capitals drawn in a 1000-unit, y-up coordinate plane."""
from fontTools.pens.areaPen import AreaPen
from fontTools.svgLib.path import parse_path

def draw(g,w):
    s=64+80*w
    h=25+29*w
    a=100
    b=a+s
    lip=19+13*w
    flare=62-8*w
    # Segment tuples let the two masters share nodes even at sharp terminals.
    def shape(start,*segments,hole=False):
        def path(seq):
            return 'M '+' '.join(map(str,start))+' '+ ' '.join(
                {2:'L',4:'Q',6:'C'}[len(seg)]+' '+' '.join(map(str,seg)) for seg in seq)+' Z'
        p=path(segments)
        pen=AreaPen()
        parse_path(p,pen)
        if (pen.value>0)!=hole:
            ends=[start]+[seg[-2:] for seg in segments]
            start=ends[-1]
            seq=[]
            for seg,end in zip(segments[::-1],ends[-2::-1]):
                seq.append(tuple(sum([seg[i:i+2] for i in range(len(seg)-4,-1,-2)],()))+end)
            p=path(seq)
        return p
    def box(x,y,X,Y):
        return shape((x,y),(x,Y),(X,Y),(X,y))
    def stem(x=a,th=s,lo=0,hi=700,top=True,base=True):
        r=x+th
        L=flare
        return shape(*([
            (x-L,lo),(x-L,lo+lip),(x-11,lo+lip+5,x,lo+lip+14,x,lo+72)] if base else [(x,lo)]),*([
            (x,hi-72),(x,hi-lip-14,x-9,hi-lip-7,x-L,hi-lip),(x-L,hi),
            (r+L,hi),(r+L,hi-lip),(r+10,hi-lip-6,r,hi-lip-14,r,hi-72)] if top else [(x,hi),(r,hi)]),*([
            (r,lo+72),(r,lo+lip+14,r+8,lo+lip+6,r+L,lo+lip),(r+L,lo)] if base else [(r,lo)]))
    def diag(l,u,t,lo=0,hi=700):
        return shape((l,lo),(u,hi),(u+t,hi),(l+t,lo))
    def foot(x,t,top=False,wide=0,y=None):
        if y is None:y=700 if top else 0
        d=-1 if top else 1
        L=flare+wide
        return shape((x-L,y),(x-L,y+d*lip),(x-4,y+d*(lip+6),x+3,y+d*45),
                     (x+t-4,y+d*45),(x+t+3,y+d*(lip+4),x+t+L,y+d*lip),(x+t+L,y))
    def oval(l,r,hole=False):
        x=(l+r)/2
        m=(r-l)/2
        top=712
        bot=-12
        if hole:
            l+=s;r-=s;top-=h+4;bot+=h+4;m-=s
        t=top-350
        return shape((l,350),(l,350+.6*t,x-.55*m,top,x,top),
                     (x+.65*m,top,r,350+.54*t,r,350),
                     (r,350-.6*t,x+.55*m,bot,x,bot),
                     (x-.65*m,bot,l,350-.54*t,l,350),hole=hole)
    def orb(l,r):
        return [oval(l,r),oval(l,r,True)]
    def arm(x,r,top):
        y=700 if top else 0
        d=-1 if top else 1
        return shape((x,y),(r,y),(r+d*6,y+d*164),
                     (r+d*6-lip-3,y+d*159),(r-50,y+d*(h+4),r-68,y+d*(h+3),r-169,y+d*(h+3)),(x,y+d*(h+3)))
    def middle(x,r,y):
        return shape((x,y-h/2),(x,y+h/2),(r-114,y+h/2),
                     (r-lip-25,y+h/2,r-lip-12,y+h/2+6,r-lip,y+107),
                     (r,y+111),(r,y-107),(r-lip,y-111),(r-lip-12,y-h/2-4,r-lip-24,y-h/2,r-114,y-h/2))
    def bowl(x,r,lo,hi,c):
        m=(lo+hi)/2
        t=(hi-lo)/2
        i=r-s
        return shape((x,lo),(x,lo+h+3),(c,lo+h+3),
                     (i-.3*(i-c),lo+h+3,i,m-.58*t,i,m),
                     (i,m+.58*t,i-.3*(i-c),hi-h-3,c,hi-h-3),
                     (x,hi-h-3),(x,hi),(c,hi),
                     (r-.36*(r-c),hi,r,m+.66*t,r,m),
                     (r,m-.66*t,r-.35*(r-c),lo,c,lo))
    def slash(x,m=341):
        return shape((x-59,m-68),(x+s+67,m+63),(x+s+67,m+63+h+9),(x-59,m-59+h))
    def cross(x,y,z):
        return box(x,y-h/2,z,y+h/2)
    def put(ch,width,*paths):
        g(ch,round(width),*paths)

    # A, a flat, slightly asymmetric apex.
    d=h+8
    t=s+6
    W=696+64*w
    apex=W*.5
    X=W-83-t
    put('A',W,diag(84,apex-13-39*w,d,0,700),
        shape((X,0),(apex-13-39*w,700),(apex+17+26*w,710),(X+t,0)),foot(84,d,wide=12),foot(X,t),cross(191+10*w,237,X-41))
    put('B',662+54*w,stem(),bowl(a+12,576+56*w,365,700,317+57*w),bowl(a+12,620+55*w,0,370,333+47*w))
    def openround(r):
        return shape((r-15,667),(r-17,492),(r-42,484),
                     (r-78,633,r-119,712-h-5,379,712-h-5),
                     (213+91*w,712-h-5,48+s,569,48+s,354),
                     (48+s,123,221+85*w,-7+h,379,-7+h),
                     (r-107,-7+h,r-68,110,r-39,208),
                     (r-11,203),(r-18,46),(r-84,11,r-182,-12,372,-12),
                     (158,-12,48,143,48,350),(48,565,194,712,379,712),
                     (r-184,712,r-101,701,r-15,667))
    put('C',675+34*w,openround(654+34*w))
    D=[stem(),bowl(a+15,684+61*w,0,700,320+54*w)]
    put('D',732+61*w,*D)
    for ch in 'ĐÐ':put(ch,732+61*w,*D,cross(17,350,b+104))
    def E(x,r):
        return [stem(x),arm(x+10,r-17,True),arm(x+10,r,False),middle(x+10,r-111,361)]
    put('E',612+66*w,*E(a,572+66*w))
    put('F',567+60*w,stem(),arm(a+11,536+60*w,True),middle(a+11,460+60*w,350))
    r=678+56*w
    put('G',r+58,shape((r-39,662),(r-44,495),(r-68,487),(r-101,633,r-138,708-h,394,708-h),
            (221+108*w,708-h,48+s,564,48+s,352),(48+s,112,224+105*w,h-6,400,h-6),
            (r-s-43,h-6,r-s,h+10,r-s,94),
            (r,94),(r,44),(r-89,5,r-215,-12,388,-12),
            (177,-12,48,130,48,350),(48,563,198,712,397,712),(r-154,712,r-93,689,r-39,662)),
            stem(r-s,s,83,338,True,False))
    x=562+6*w
    H=[stem(),stem(x),cross(a+12,359,x+22)]
    put('H',x+b,*H)
    put('Ħ',x+b,*H,cross(42,535,x+s+58))
    put('I',b+100,stem())
    put('J',299+84*w,stem(135,s,192,700,True,False),
        shape((135,201),(135,-23,66,-48,-12,-82),(-5,-109),(98,-89,135+s,-24,135+s,201)))
    put('K',684+80*w,stem(),diag(b-h-23,540+57*w,h+15,224-36*w),foot(540+57*w,h+15,True,15),
        shape((508+11*w,0),(508+11*w+s+26,0),(313+90*w,428),(246+25*w,353-45*w)),foot(508+11*w,s+26))
    L=[stem(),arm(a+9,539+65*w,False)]
    put('L',586+65*w,*L)
    put('Ł',586+65*w,*L,slash(a))
    r=690+45*w
    mid=445+50*w
    put('M',r+b,stem(a,h+7),stem(r),
        shape((a,700),(a+s+10,700),(mid+16+39*w,98+62*w),(r,700),(r+44+45*w,700),(mid+3+43*w,5),(mid-23,5)))
    r=592+90*w
    n=[stem(a,h+8)]
    # The diagonal narrows into a beak on the baseline.
    n.append(shape((a,700),(a+s+24,700),(r+h+8,74+60*w),(r+h+8,-6),(r+6,-6)))
    put('N',r+h+106,*n,stem(r,h+8,52,700,True,False))
    put('Ŋ',r+s+100,*n,stem(r,s,0,700,True,False),
        shape((r,4),(r,-142,r-67,-205,r-151,-227),(r-146,-250),(r-1,-234,r+s,-181,r+s,4)))
    W=732+62*w
    O=orb(48,W-48)
    put('O',W,*O)
    put('Ø',W,*O,diag(100,584+55*w,h+13,-65,763))
    put('P',607+75*w,stem(),bowl(a+12,572+75*w,298,700,299+76*w))
    put('Q',W,*O,shape((W*.41,16),(W*.64,-34,W*.69,-103,W-59,-103),
        (W-34,-103,W-13,-95,W+6,-87),(W+16,-111),
        (W-29,-141,W-62,-160-38*w,W-118,-160-38*w),
        (W-221,-160-38*w,W*.54,-65,W*.4,6)))
    put('R',675+91*w,stem(),bowl(a+12,567+68*w,336,700,296+60*w),
        shape((263+52*w,353),(320+52*w,330,336+62*w,309,392+64*w,198),
              (458+64*w,67,498+70*w,-5,583+76*w,-5),
              (610+74*w,-5,639+81*w,-1,665+88*w,9),(665+88*w,30),
              (568+86*w,31,548+104*w,92,483+101*w,215),
              (439+101*w,298,405+94*w,348,331+54*w,353)))
    r=550+54*w
    put('S',r+38,shape((r-41,663),(r-46,501),(r-69,496),
        (r-99,625,r-165,710-h,282+29*w,710-h),
        (189+41*w,710-h,109+65*w,626,109+65*w,550-20*w),
        (109+65*w,384+52*w,r,419+42*w,r,201),
        (r,63,r-112,-12,280+23*w,-12),
        (182,-12,113,9,52,42),(52,216),(78,221),
        (109,80,179,h-8,282+31*w,h-8),
        (401+40*w,h-8,r-58-60*w,69+35*w,r-58-60*w,152+26*w),
        (r-58-60*w,326-53*w,58,291-46*w,58,516),
        (58,638,163,712,290+34*w,712),(403+41*w,712,r-91,689,r-41,663)))
    r=589+78*w
    x=(r+37-s)/2
    T=[stem(x,s,0,700,False),arm(x+9,r,True),
       shape((x+15,700),(36,700),(30,533),(52+9*w,534),(87,685-h,92,697-h,190,697-h),(x+15,697-h))]
    put('T',r+31,*T)
    put('Ŧ',r+31,*T,cross(x-105,355,x+s+105))
    x=550+95*w
    put('U',x+h+109,stem(90,s,254,700,True,False),stem(x,h+9,254,700,True,False),
       shape((90,262),(90,69,174,-12,347+72*w,-12),(513+68*w,-12,x+h+9,90,x+h+9,262),
             (x,262),(x,106,488+70*w,h+6,359+82*w,h+6),(208+136*w,h+6,90+s,105,90+s,262)))
    x=570+95*w
    m=318+34*w
    put('V',x+d+79,foot(81,t,True),foot(x,d,True,12),
       shape((81,700),(81+t,700),(m+34+53*w,82+81*w),(x,700),(x+d,700),(m+14+32*w,-8),(m-9,-8)))
    x=885+119*w
    m=278+28*w
    n=641+56*w
    put('W',x+d+77,foot(78,t,True),foot(x,d,True,10),foot(434+22*w,t,True),
       shape((78,700),(78+t,700),(m+32+48*w,103+68*w),(442+36*w,685),
             (479+71*w,685),(m+19+33*w,-8),(m-8,-8)),
       shape((434+22*w,700),(434+22*w+t,700),(n+35+58*w,88+72*w),(x,700),(x+d,700),(n+19+33*w,-8),(n-8,-8)))
    x=489+15*w
    y=542+69*w
    put('X',x+t+86,foot(83,t,True),foot(x,t),foot(78,d,False,9),foot(y,d,True,9),
        diag(x,83,t),diag(78,y,d))
    x=530+100*w
    m=289+11*w
    put('Y',x+d+75,foot(77,t,True),foot(x,d,True,8),stem(m,s,0,285,False),
        shape((77,700),(77+t,700),(m+s-8,332),(x,700),(x+d,700),(m+s,275),(m,275)))
    x=570+77*w
    put('Z',x+52,shape((57,700),(x,700),(x,679),(56+t,3+h),
        (x-168,3+h),(x-74,3+h,x-59,20+h,x-15,177),(x+8,172),(x-6,0),(39,0),(39,23),
        (x-t-16,697-h),(215,697-h),(114,697-h,105,678-h,75,534),(51,537)))
    x=492+25*w
    put('Æ',x+509+70*w,*E(x,x+464+70*w),
        foot(82,d,False,10),diag(82,x-13,d),cross(232,252,x+11))
    x=481+26*w
    put('Œ',x+500+63*w,*E(x,x+452+63*w),shape((x+25,700),(369,700),
        (187,700,48,570,48,350),(48,131,166,0,357,0),(x+32,0),
        (x+32,h+4),(372+33*w,h+4),(211+105*w,h+4,48+s,155,48+s,350),
        (48+s,566,224+105*w,696-h,379+24*w,696-h),(x+25,696-h)))
    put('Þ',609+74*w,stem(),bowl(a+12,575+75*w,166,566,297+74*w))
    r=640+80*w
    put('ẞ',r+46,stem(a,s,0,529,False),shape((a,521),(a,634,198,712,356+45*w,712),
        (460+45*w,712,533+59*w,683,r-37,619),(r-233+39*w,391),
        (r-71,367,r,299,r,187),(r,63,r-92,-12,422+66*w,-12),
        (358+75*w,-12,302+75*w,5,270+75*w,22),(273+75*w,149),
        (297+75*w,153),(315+75*w,59,344+75*w,h-7,418+66*w,h-7),
        (511+37*w,h-7,r-s,98,r-s,178),
        (r-s,279,488+17*w,318-12*w,336+40*w,334-20*w),
        (331+40*w,352-20*w),(r-s-47,604),
        (449+26*w,671,390+65*w,708-h,353+30*w,708-h),
        (214+124*w,708-h,b,601,b,521)))
