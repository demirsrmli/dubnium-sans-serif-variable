"""Set family-wide vertical bounds, style linking and rendering policy."""
from fontTools.ttLib import TTFont, newTable
from fontTools.ttLib.tables.ttProgram import Program
from fontTools.otlLib.builder import buildStatTable
from fontTools.varLib.instancer import instantiateVariableFont, OverlapMode
from design import HERE, STYLES

dest=HERE.parent/'fonts'
vf=dest/'variable'/'DubniumSerif[wght].ttf'
f=TTFont(vf,recalcTimestamp=False)
values=[dict(value=wt,name=style,**({'flags':2,'linkedValue':700} if wt==400 else {}))
        for wt,style in STYLES.items()]
buildStatTable(f,[dict(tag='wght',name='Weight',values=values)],elidedFallbackName='Regular')
f['meta']=newTable('meta')
f['meta'].data={'dlng':'Latn','slng':'Latn'}
f['gasp']=newTable('gasp')
f['gasp'].gaspRange={65535:15}
f['prep']=newTable('prep')
f['prep'].program=Program()
f['prep'].program.fromBytecode(bytes.fromhex('b8 01 ff 85 b0 04 8d'))
f['maxp'].maxStackElements=2
f['head'].modified=f['head'].created
from fontTools.ttLib.removeOverlaps import componentsOverlap
import pathops
gs=f.getGlyphSet()
def intersects(glyph):
    path=pathops.Path()
    glyph.draw(path.getPen(glyphSet=gs))
    contours=list(path.contours)
    for i,left in enumerate(contours):
        for right in contours[:i]:
            overlap=pathops.op(left,right,pathops.PathOp.INTERSECTION).area
            if overlap>.1 and (left.clockwise==right.clockwise or overlap<min(left.area,right.area)-.1):
                return True
    return False
for n,g in f['glyf'].glyphs.items():
    g.expand(f['glyf'])
    # The C inside the copyright ring is entirely inside its counter.
    if g.numberOfContours>1 and n!='copyright' and intersects(gs[n]):g.flags[0]|=0x40
    if g.isComposite() and len(g.components)>1 and componentsOverlap(g,gs):g.components[0].flags|=0x400
high,low=0,0
statics=[]
for wt,style in STYLES.items():
    static=instantiateVariableFont(f,dict(wght=wt),updateFontNames=True,overlap=OverlapMode.REMOVE)
    for gl in static['glyf'].glyphs.values():
        gl.recalcBounds(static['glyf'])
        high=max(high,gl.yMax)
        low=min(low,gl.yMin)
    statics.append((static,style))
for font in [f]+[x[0] for x in statics]:
    font['OS/2'].usWinAscent=high
    font['OS/2'].usWinDescent=-low
    font.recalcTimestamp=False
for static,style in statics:
    static.save(dest/'ttf'/f'DubniumSerif-{style}.ttf')
f.save(vf)
f.flavor='woff2'
f.save(dest/'webfonts'/'DubniumSerif.woff2')
print(len(f.getBestCmap()),'codepoints,',len(f.getGlyphOrder()),'glyphs. Vertical bounds:',low,high)
