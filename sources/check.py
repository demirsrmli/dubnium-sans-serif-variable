"""Run from any directory with the project requirements installed."""
from pathlib import Path
from fontTools.ttLib import TTFont
import uharfbuzz as hb
from glyphsets import unicodes_per_glyphset
import ots
from string import ascii_letters, digits
import pathops

root=Path(__file__).resolve().parents[1]
path=root/'fonts/variable/DubniumSerif[wght].ttf'
tt=TTFont(path)
core=set(unicodes_per_glyphset('GF_Latin_Core'))
assert len(core)==319 and core<=tt.getBestCmap().keys()
assert [i.coordinates['wght'] for i in tt['fvar'].instances]==list(range(300,801,100))
assert tt['name'].getDebugName(0)==(root/'OFL.txt').read_text().splitlines()[0]
assert tt['OS/2'].fsType==0
for file in sorted((root/'fonts').glob('*/*')):
    if file.suffix in ('.woff2','.ttf'):
        ots.sanitize(str(file),check=True,capture_output=True)
        font=TTFont(file)
        assert font.getBestCmap().keys()==tt.getBestCmap().keys()
        assert font['name'].getDebugName(9)=='Demir Sürmeli'
        print(file.name,'OK')
font=hb.Font(hb.Face(path.read_bytes()))
def shape(text,lang='tr',**features):
    buf=hb.Buffer()
    buf.add_str(text)
    buf.guess_segment_properties()
    buf.language=lang
    hb.shape(font,buf,features)
    return [(i.codepoint,j.x_advance) for i,j in zip(buf.glyph_infos,buf.glyph_positions)]
for wt in range(300,801,25):
    font.set_variations({'wght':wt})
    for text in ['İstanbul, İzmir, Iğdır, Çeşme, Şişli, Üsküdar, Ödemiş. ₺12,50',
                 'Çağrı • Dvořák • Zażółć gęślą jaźń • Azərbaycan • Tū', 
                 'København, Reykjavík, Łódź, București, München, São Paulo.']:
        assert all(g for g,_ in shape(text)), text
    assert shape('İğüşçö')==shape('I\u0307g\u0306u\u0308s\u0327c\u0327o\u0308')
    assert all(g for g,_ in shape('Ɓɓ Ɗɗ Ƙƙ Ƴƴ Ɛɛ Ɔɔ Ɲɲ ẹ́ ọ̀ Ǥǥ Ǯǯ'))
    assert shape('ABC',c2sc=True)==shape('abc',smcp=True)
    assert shape('ı',smcp=True)!=shape('i',smcp=True)
    assert len(set(x for g,x in shape(digits,tnum=True)))==1
    assert len(set(x for g,x in shape(digits)))>1
    assert sum(x for g,x in shape('AV'))<sum(x for g,x in shape('AV',kern=False))
print('Shaping OK at 21 positions')
chars=ascii_letters+'ÇĞİŞÖÜçğıöşü'+digits+'.,’”'
for wt in (300,400,580,800):
    font.set_variations({'wght':wt})
    gs=tt.getGlyphSet(location={'wght':wt})
    paths={}
    for c in chars:
        p=pathops.Path()
        gs[tt.getBestCmap()[ord(c)]].draw(p.getPen(glyphSet=gs))
        paths[c]=p
    for a in chars:
        for b in chars:
            advance=shape(a+b,'en')[0][1]
            if paths[a].bounds[2]<paths[b].bounds[0]+advance:continue
            right=paths[b].transform(1,0,0,1,advance,0)
            assert pathops.op(paths[a],right,pathops.PathOp.INTERSECTION).area<=1,(wt,a+b)
print(len(chars)**2,'pairs OK at each of four weights')
