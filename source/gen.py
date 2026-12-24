# Draws the LFMsoftware logo files and banners. All letters become outlines.
# Run: python3 gen.py && NODE_PATH=$(npm root -g) node r.js
import os
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.boundsPen import BoundsPen
from fontTools.pens.transformPen import TransformPen
H=os.path.dirname(os.path.abspath(__file__));R=os.path.dirname(H)
XB=TTFont(H+'/fonts/InterDisplay-ExtraBold.ttf');BD=TTFont(H+'/fonts/Inter-Bold.ttf')
Y='#FFD21F';B='#4AA3FF';N='#0B1F3A';P='#12294A';E='#2B4672';W='#F2F6FB'
def kern(f,a,b):
    for l in f['GPOS'].table.LookupList.Lookup:
        for s in l.SubTable:
            s=getattr(s,'ExtSubTable',s)
            if s.LookupType!=2 or a not in s.Coverage.glyphs: continue
            if s.Format==1:
                for r in s.PairSet[s.Coverage.glyphs.index(a)].PairValueRecord:
                    if r.SecondGlyph==b: return getattr(r.Value1,'XAdvance',0) or 0
            else:
                v=s.Class1Record[s.ClassDef1.classDefs.get(a,0)].Class2Record[s.ClassDef2.classDefs.get(b,0)].Value1
                k=getattr(v,'XAdvance',0) or 0
                if k: return k
    return 0
def line(f,txt,track=0):
    gs=f.getGlyphSet();cm=f.getBestCmap();x=0;o=[];prev=None
    for c in txt:
        g=cm[ord(c)]
        if prev: x+=kern(f,prev,g)
        o.append((g,x));x+=gs[g].width+track;prev=g
    return gs,o
def draw(f,txt,x,base,size=None,width=None,track=0):
    """Outline of txt; ink starts at x. Give the font size or the ink width."""
    t=track*f['head'].unitsPerEm;gs,o=line(f,txt,t);b=BoundsPen(gs)
    for g,gx in o: gs[g].draw(TransformPen(b,(1,0,0,1,gx,0)))
    x0,_,x1,_=b.bounds;s=width/(x1-x0) if width else size/f['head'].unitsPerEm
    p=SVGPathPen(gs,lambda v:f'{v:.2f}'.rstrip('0').rstrip('.'))
    for g,gx in o: gs[g].draw(TransformPen(p,(s,0,0,-s,x+(gx-x0)*s,base)))
    return p.getCommands(),(x1-x0)*s
def logo():
    # same LFM as the LFMconnect logo, taken from its file, with "software" below
    import re
    d=re.search(r' d="([^"]*)"',open(H+'/lfmconnect-text.svg').read())[1]
    top=[s+'Z' for s in d.split('Z') if s]
    top=''.join(s for s in top if min(float(v) for v in re.findall(r'[ V](-?[\d.]+)',s) or [999])<290 and float(re.match(r'M[\d.]+ ([\d.]+)',s)[1])<290)
    return top+draw(XB,'software',64,376,width=384,track=-.02)[0]
LG=logo()
C='<!-- SPDX-FileCopyrightText: © 2026 Kauto Huopio OH2LFM -->\n'
def out(name,w,h,body,label):
    open(f'{R}/{name}.svg','w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" role="img" aria-label="{label}">\n{C}{body}\n</svg>\n')
yl=f'<path fill="{Y}" d="{LG}"/>'
out('logo/lfmsoftware-text',512,512,yl,'LFMsoftware')
out('logo/lfmsoftware-icon',512,512,f'<rect width="512" height="512" rx="102.4" fill="{N}"/>'+yl,'LFMsoftware')
out('logo/lfmsoftware-icon-square',512,512,f'<rect width="512" height="512" fill="{N}"/>'+yl,'LFMsoftware')
def art(x,y,k):
    """A chip (hardware) with </> in it (software) and an antenna on top (ham radio)."""
    g=[f'<g transform="translate({x} {y}) scale({k})" fill="none" stroke-linecap="round" stroke-linejoin="round">']
    for p in (-42,-14,14,42):
        g.append(f'<path d="M-70 {p}H-92M70 {p}H92M{p} 70V92" stroke="{E}" stroke-width="7"/>')
    g.append(f'<rect x="-70" y="-70" width="140" height="140" rx="14" fill="{P}" stroke="{E}" stroke-width="6"/>')
    g.append(f'<path d="M-24 -24L-48 0L-24 24M24 -24L48 0L24 24M9 -32L-9 32" stroke="{W}" stroke-width="9"/>')
    g.append(f'<path d="M0 -73V-140" stroke="{E}" stroke-width="7"/>')
    for i,r in enumerate((30,56,82)):
        d=r*.707;a=-150
        g.append(f'<path d="M{d:.1f} {a-d:.1f}A{r} {r} 0 0 1 {d:.1f} {a+d:.1f}M{-d:.1f} {a-d:.1f}A{r} {r} 0 0 0 {-d:.1f} {a+d:.1f}" stroke="{B}" stroke-width="7" opacity="{1-.27*i:.2f}"/>')
    g.append(f'<circle cx="0" cy="-150" r="11" fill="{Y}"/></g>');return ''.join(g)
S=('Software and hardware projects','with ham clue included')
def banner(name,w,h,r,lx,ly,lw,tx,ty,ts,ax,ay,ak):
    s=lw/384
    b=f'<rect width="{w}" height="{h}" rx="{r}" fill="{N}"/>'+art(ax,ay,ak)
    b+=f'<g transform="translate({lx} {ly}) scale({s:.4f}) translate(-64 -130.42)">{yl}</g>'
    for i,l in enumerate(S): b+=f'<path fill="{W}" d="{draw(BD,l,tx,ty+i*ts*1.25,size=ts,track=-.01)[0]}"/>'
    out(name,w,h,b,'LFMsoftware: '+' '.join(S))
banner('profile/images/banner',1280,320,20,70,82,244,372,151,40,1125,210,.86)
banner('logo/social-preview',1280,640,0,100,95,330,100,445,50,1060,413,1.6)
