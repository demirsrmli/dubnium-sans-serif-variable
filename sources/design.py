"""Generate the three editable masters, their layout features and designspace."""
import json
from pathlib import Path
from unicodedata import normalize, category
from fontTools.agl import UV2AGL
from fontTools.designspaceLib import DesignSpaceDocument
from fontTools.misc.transform import Transform
from fontTools.pens.transformPen import TransformPen
from fontTools.pens.reverseContourPen import ReverseContourPen
from fontTools.svgLib.path import parse_path
from ufoLib2 import Font
from ufoLib2.objects import Component
from glyphsets import unicodes_per_glyphset
from symbols import disc
import caps, lower, figures, symbols, west

HERE=Path(__file__).resolve().parent
NAME='Dubnium Serif'
URL='https://github.com/demirsrmli/dubnium-sans-serif-variable'
COPY=(HERE.parent/'OFL.txt').read_text().splitlines()[0]
LICENSE='This Font Software is licensed under the SIL Open Font License, Version 1.1. This license is available with a FAQ at: https://openfontlicense.org'
STYLES={300:'Light',400:'Regular',500:'Medium',600:'SemiBold',700:'Bold',800:'ExtraBold'}
CORE=set(unicodes_per_glyphset('GF_Latin_Core'))

def name(c):
    if len(c)!=1: return c
    return UV2AGL.get(ord(c),f'uni{ord(c):04X}')


def master(weight):
    w=(weight-300)/500
    font=Font()
    info=font.info
    info.familyName=NAME
    info.styleName=STYLES[weight]
    info.versionMajor=1
    info.versionMinor=100
    info.unitsPerEm=1000
    info.capHeight=700
    info.xHeight=480
    info.ascender=735
    info.descender=-210
    info.openTypeHheaAscender=info.openTypeOS2TypoAscender=975
    info.openTypeHheaDescender=info.openTypeOS2TypoDescender=-275
    info.openTypeHheaLineGap=info.openTypeOS2TypoLineGap=0
    info.openTypeOS2WinAscent=934
    info.openTypeOS2WinDescent=377
    info.openTypeOS2Selection=[7,8]
    info.openTypeOS2Type=[]
    info.openTypeOS2WeightClass=weight
    info.openTypeOS2VendorID='DSRM'
    info.openTypeNameDesigner=info.openTypeNameManufacturer='Demir Sürmeli'
    info.openTypeNameDesignerURL='https://github.com/demirsrmli'
    info.openTypeNameManufacturerURL=URL
    info.openTypeNameLicense=LICENSE
    info.openTypeNameLicenseURL='https://openfontlicense.org'
    info.openTypeHeadCreated='2026/12/26 00:00:00'
    info.postscriptUnderlinePosition=-110
    info.postscriptUnderlineThickness=53
    info.copyright=COPY
    chars={}
    def g(c,advance,*paths):
        assert c not in chars, c
        glyph=font.newGlyph(name(c))
        chars[c]=glyph
        glyph.width=round(advance)
        if len(c)==1: glyph.unicode=ord(c)
        for path in paths:
            parse_path(path, glyph.getPen())
        return glyph
    for mod in (symbols,caps,lower,figures): mod.draw(g,w)
    def extended(emit,level):
        raw={}
        def save(c,width,*paths):raw[c]=(width,paths)
        for m in (caps,lower):m.draw(save,level)
        west.draw(emit,level,raw)
    extended(g,w)
    g('\u2028',0)
    g('\u2029',0)
    g('\u0329',0,symbols.line(0,-45,0,-190,34+24*w))
    for c,b,y in [('Ɵ','O',350),('ɵ','o',240)]:
        wide=chars[b].width
        gl=g(c,wide,symbols.line(85,y,wide-85,y,26+27*w))
        chars[b].draw(gl.getPen())
    def put(gl,c,x=0,y=0):
        gl.components.append(Component(name(c),Transform().translate(round(x),round(y))))
    def scaled(gl,c,scale,x,y,yscale=None):
        sy=yscale if yscale is not None else scale
        pen=gl.getPen()
        if scale*sy<0: pen=ReverseContourPen(pen)
        chars[c].draw(TransformPen(pen,Transform(scale,0,0,sy,x,y)))
    scaled(g('ʒ',chars['Ʒ'].width*.83),'Ʒ',.83,0,-184,.95)
    for c,b in [('Ǥ','G'),('ǥ','g')]:
        wide=chars[b].width
        gl=g(c,wide+15,symbols.line(wide-240,192 if b=='G' else -80,wide+4,192 if b=='G' else -80,28+26*w))
        chars[b].draw(gl.getPen())
    def ring(c,letter,r,cy,scale):
        wide=r*2+86
        gl=g(c,wide,disc(wide/2,cy,r),disc(wide/2,cy,r-32-w*12,True))
        scaled(gl,letter,scale,(wide-scale*chars[letter].width)/2,cy-scale*350)
    ring('©','C',350,350,.58)
    ring('®','R',234,477,.38)
    put(g('ʻ',chars['‘'].width),'‘')
    put(g('ʼ',chars['’'].width),'’')
    scaled(g('ə',chars['e'].width),'e',-1,chars['e'].width,480)
    wide=chars['N'].width
    gl=g('№',wide+362)
    scaled(gl,'N',1,0,0)
    scaled(gl,'o',.63,wide,390)
    scaled(gl,'–',.60,wide,173)
    gl=g('ŉ',chars['n'].width+144)
    put(gl,'’',-18,0)
    put(gl,'n',144)
    tm=g('™',766)
    scaled(tm,'T',.44,24,392)
    scaled(tm,'M',.44,332,392)
    for c,base in zip(')]}','([{'):
        wide=chars[base].width
        scaled(g(c,wide),base,-1,wide,0,1)
    if '?' in chars:
        wide=chars['?'].width
        scaled(g('¿',wide),'?',-1,wide,480)
    for c,base in zip('ªº¹²³','ao123'):
        scale=.62 if base.islower() else .58
        wide=round(chars[base].width*scale)+40
        scaled(g(c,wide),base,scale,20,700-(480 if base.islower() else 700)*scale)
    for c,base in [('¼','14'),('½','12'),('¾','34')]:
        gl=g(c,830)
        scaled(gl,base[0],.54,28,322)
        scaled(gl,base[1],.54,496,0)
        scaled(gl,'/',.87,244,79)
    for c,base in [('ĳ','ij'),('Ĳ','IJ'),('Ŀ','L·'),('ŀ','l·')]:
        gl=g(c,sum(chars[x].width for x in base))
        put(gl,base[0])
        put(gl,base[1],chars[base[0]].width)
    for c in '0123456789':
        gl=g(name(c)+'.tf',580)
        put(gl,c,(580-chars[c].width)/2)
    put(g('idotaccent',chars['i'].width),'i')
    for c,mark in zip('`´ˆ˜¯˘˙¨˚˝ˇ¸˛','\u0300\u0301\u0302\u0303\u0304\u0306\u0307\u0308\u030a\u030b\u030c\u0327\u0328'):
        put(g(c,448),mark,224,0 if ord(mark)>=0x320 else 480)
    # Optical centres for off-axis shapes. Top attachments and bottom attachments
    # are independent so that the right edge can carry a Polish ogonek.
    def anchor(c,mark):
        wide=chars[c].width
        mid=wide*({'r':.41,'L':.24,'F':.41,'J':.58,'a':.48,'f':.54}.get(c,.5))
        if mark=='\u0328':
            return (wide*dict(A=.84,a=.80,I=.66,i=.66,U=.66,u=.81,E=.84,e=.63).get(c,.63),0)
        if ord(mark)>=0x320:
            return mid, -203 if c in 'gjypqŋȷ' else 0
        return mid, (700 if c.isupper() else 738 if c in 'bdfhkltþł' else 480)
    def zone(mark):
        return 'ogonek' if mark=='\u0328' else 'bottom' if ord(mark)>=0x320 else 'top'
    def add_anchor(gl,key,x,y):
        gl.appendAnchor(dict(name=key,x=round(x),y=round(y)))
    for c,gl in list(chars.items()):
        if len(c)!=1:continue
        if category(c)=='Mn':
            z=zone(c)
            add_anchor(gl,'_'+z,0,0)
            add_anchor(gl,z,0,193 if z=='top' else -215)
        elif c.isalpha() or c=='◌':
            for m in ('\u0301','\u0326','\u0328'):
                add_anchor(gl,zone(m),*anchor(c,m))
    # Compose Latin Extended-A and other canonical single-mark forms.
    for u in sorted(CORE | set(range(0xC0,0x250)) | set(range(0x1E00,0x1F00))):
        c=chr(u)
        if c in chars:continue
        nfd=normalize('NFD',c)
        if len(nfd)!=2:continue
        base,mark=nfd
        if base not in chars or mark not in chars or category(mark)!='Mn':continue
        if mark=='\u0327' and base in 'GKLNRklnr':
            mark='\u0326'
        if base in 'ij' and zone(mark)=='top':base='ı' if base=='i' else 'ȷ'
        wide=chars[base].width
        x,y=anchor(base,mark)
        if c in 'Ľľťď':
            x=wide+(0 if c=='ť' else 37) if c!='Ľ' else wide*.61
            y=0
            if c!='Ľ':wide+=115
            mark='caroncomb.alt'
        if c=='ģ':
            mark='\u0301'
            x,y=wide*.46,495
        if c=='Ť':x=wide*.5
        gl=g(c,wide)
        put(gl,base)
        put(gl,mark,x,y)
        for m in ('\u0301','\u0326','\u0328'):
            ax,ay=anchor(base,m)
            if mark!='caroncomb.alt' and zone(m)==zone(mark):
                ay+=198 if zone(m)=='top' else -213
            add_anchor(gl,zone(m),ax,ay)
    for c,base in zip('ỆệỘộ','ẸẹỌọ'):
        gl=g(c,chars[base].width)
        put(gl,normalize('NFD',base)[0])
        put(gl,'\u0323',gl.width/2)
        put(gl,'\u0302',gl.width/2,700 if c.isupper() else 480)
    gl=g('dotlessi.ogonek',chars['ı'].width)
    put(gl,'ı')
    put(gl,'\u0328',gl.width*.66)
    add_anchor(gl,'top',gl.width/2,480)
    gl=g('dotlessi.below',chars['ı'].width)
    put(gl,'ı')
    put(gl,'\u0323',gl.width/2)
    add_anchor(gl,'top',gl.width/2,480)
    add_anchor(chars['idotaccent'],'top',chars['i'].width/2,480)
    # Small caps use separate optical masters. Give the hairlines extra ink
    # at text weights and leave space around the reduced sidebearings.
    def small(c,width,*paths):
        factor=.825+.035*w
        gl=g(name(c)+'.sc',width*factor+18)
        pen=TransformPen(gl.getPen(),Transform(factor,0,0,.78,9,0))
        for path in paths:parse_path(path,pen)
    caps.draw(small,.16+.84*w)
    extended(lambda c,width,*p:small(c,width,*p) if c.isupper() else None,.16+.84*w)
    for c in 'ƏĲĿƟƷǤ':
        wide=chars[c].width*.825+18
        gl=g(name(c)+'.sc',wide)
        for comp in chars[c].components:
            put(gl,comp.baseGlyph+'.sc' if comp.baseGlyph!='periodcentered' else '·',comp.transformation.dx*.825,0)
        if not gl.components:scaled(gl,c,.825,9,0,.78)
    subs=[]
    for c in list(chars):
        if len(c)!=1 or not c.islower() or c in 'ệộ':continue
        upper='ẞ' if c=='ß' else c.upper()
        if len(upper)!=1 or upper not in chars:continue
        target=name(upper)+'.sc'
        if target not in chars:
            base=normalize('NFD',upper)[0]
            if name(base)+'.sc' not in chars:continue
            smallbase=name(base)+'.sc'
            components=chars[upper].components
            if len(components)!=2:continue
            gl=g(target,chars[smallbase].width)
            put(gl,smallbase)
            component=components[1]
            m=component.baseGlyph
            tr=component.transformation
            if m=='caroncomb.alt':
                put(gl,m,gl.width*.72,-145)
            else:
                put(gl,m,gl.width*(tr.dx/chars[upper].width),546 if tr.dy>0 else 0)
        subs.append((name(c),target))
    gl=g('Idotaccent.sc',chars['I.sc'].width)
    put(gl,'I.sc')
    put(gl,'\u0307',gl.width/2,546)
    subs.append(('idotaccent','Idotaccent.sc'))

    for c,b,m in [('ǰ','J','\u030c'),('ẗ','T','\u0308'),('ẘ','W','\u030a'),('ẙ','Y','\u030a')]:
        target=name(c)+'.sc'
        gl=g(target,chars[b+'.sc'].width)
        put(gl,b+'.sc')
        put(gl,m,gl.width/2,546)
        subs.append((name(c),target))
    gl=g('napostrophe.sc',chars['N.sc'].width+158)
    put(gl,'’',-20,-85)
    put(gl,'N.sc',158)
    subs.extend([('mu','M.sc'),('napostrophe','napostrophe.sc'),(name('ȷ'),'J.sc'),('dotlessi.below',name('Ị')+'.sc')])
    for c,b in zip('ỆỘ','ẸỌ'):
        target=name(c)+'.sc'
        gl=g(target,chars[name(b)+'.sc'].width)
        put(gl,normalize('NFD',b)[0]+'.sc')
        put(gl,'\u0323',gl.width/2)
        put(gl,'\u0302',gl.width/2,546)
        subs.append((name(c.lower()),target))
    subs.append(('dotlessi.ogonek',name('Į')+'.sc'))
    missing=CORE-{ord(c) for c in chars if len(c)==1}
    assert not missing, ''.join(map(chr,sorted(missing)))
    font.glyphOrder=['.notdef']+sorted((gl.name for gl in font if gl.name!='.notdef'),
                                   key=lambda n:font[n].unicode or 0xFFFF)
    font.features.text="""languagesystem DFLT dflt;
languagesystem latn dflt;
languagesystem latn AZE;
languagesystem latn TRK;
languagesystem latn CAT;
feature locl {
  script latn;
  language AZE;
  sub i by idotaccent;
  language TRK;
  sub i by idotaccent;
  language CAT;
  sub l periodcentered' l by periodcentered.loclCAT;
  sub L periodcentered' L by periodcentered.loclCAT.case;
} locl;
@above = [gravecomb acutecomb uni0302 tildecomb uni0304 uni0306 uni0307 uni0308 uni030A uni030B uni030C];
feature ccmp {
  sub i' @above by dotlessi;
  sub idotaccent' @above by dotlessi;
  sub j' @above by uni0237;
  sub uni1ECB' @above by dotlessi.below;
  sub iogonek' @above by dotlessi.ogonek;
} ccmp;
feature tnum {
  sub [zero one two three four five six seven eight nine] by
      [zero.tf one.tf two.tf three.tf four.tf five.tf six.tf seven.tf eight.tf nine.tf];
} tnum;
"""
    font.features.text+='feature smcp {\n'+''.join(f'  sub {a} by {b};\n' for a,b in subs)+'} smcp;\n'
    caps_pairs=[(name(c),name(c)+'.sc') for c in chars if len(c)==1 and category(c)=='Lu']
    font.features.text+='feature c2sc {\n'+''.join(f'  sub {a} by {b};\n' for a,b in caps_pairs)+'} c2sc;\n'
    # Extend optical pairs to their precomposed equivalents.
    groups={}
    for c in chars:
        if len(c)==1:
            b=normalize('NFD',c)[0]
            if c in 'Øø': b='O' if c=='Ø' else 'o'
            if c=='ı': b='i'
            groups.setdefault(b,[]).append(name(c))
    def kern(left,right,value):
        for a in left:
            for b in right:
                for x in groups[a]:
                    for y in groups[b]:
                        font.kerning[x,y]=round(value*(1-.20*w))
    kern('A','VWY',-85)
    kern('A','T',-63)
    kern('A','CGOQ',-24)
    kern('A','vwy',-25)
    kern('A','’”',-70)
    kern('L','VWYT',-76)
    kern('L','’”',-74)
    kern('L','CGOQ',-18)
    kern('P','A',-57)
    kern('P','aeo',-16)
    kern('PF','.,',-79)
    kern('F','A',-44)
    kern('F','aceo',-24)
    kern('T','A',-63)
    kern('T','aceos',-67)
    kern('T','urwy',-41)
    kern('T','CGOQ',-20)
    kern('VWY','A',-78)
    kern('VWY','aceos',-48)
    kern('VWY','ur',-25)
    kern('VWY','CGOQ',-20)
    kern('VWYT','.,',-73)
    kern('KX','CGOQeo',-25)
    kern('K','vy',-25)
    kern('OD','AVWXY',-22)
    kern('r','.,',-35)
    kern('vwy','.,',-43)
    kern('vwy','aeo',-12)
    kern('‘“','A',-66)
    kern('f','fijl',22)
    kern('f','’”',52)
    for c in 'ìíîï':font.kerning['f',name(c)]=82
    # Exceptions proofed across the axis for overhanging accents and tails.
    for (a,b),amount in json.loads((HERE/'spacing.json').read_text()).items():
        font.kerning[name(a),name(b)]=amount
    return font


def generate():
    doc=DesignSpaceDocument()
    doc.addAxisDescriptor(name='Weight',tag='wght',minimum=300,default=400,maximum=800,map=[(300,300),(400,400),(500,507),(600,611),(700,709),(800,800)])
    for wt,style in STYLES.items():
        stem='DubniumSerif-'+style
        if wt in (300,400,800):
            ufo=master(wt)
            file=HERE/(stem+'.ufoz')
            ufo.save(file,structure='zip',overwrite=True)
            doc.addSourceDescriptor(path=str(file),name=stem,familyName=NAME,
                                    styleName=style,location={'Weight':wt},copyInfo=wt==400)
        doc.addInstanceDescriptor(name=stem,styleName=style,familyName=NAME,
                                  postScriptFontName=stem,location={'Weight':doc.axes[0].map_forward(wt)})
    doc.write(HERE/'DubniumSerif.designspace')


if __name__=='__main__':
    generate()
