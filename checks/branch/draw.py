from PIL import Image, ImageDraw, ImageFont
import sys
from functools import lru_cache
W,H=1960,1070
a=2
ink='#132e46';muted='#52657b';base='#fbfaf7';cyan='#0a786f';blue='#416a9b';amber='#b5441c';linec='#bdced1'
im=Image.new('RGB',(W*a,H*a),base);d=ImageDraw.Draw(im)
@lru_cache(None)
def font(h,b):
    return ImageFont.truetype('msjhbd.ttc' if b else 'msjh.ttc',h*a)
def label(x,y,t,h,c=ink,b=False,p='mm'):
    d.text((x*a,y*a),t,fill=c,font=font(h,b),anchor=p)
def line(x,y,u,v,c=linec,w=3):d.line([x*a,y*a,u*a,v*a],fill=c,width=w*a)
def dot(x,y,r,c):
    d.ellipse(((x-r)*a,(y-r)*a,(x+r)*a,(y+r)*a),fill=c)
def pt(x,y,n,r):
    dot(x,y,r,cyan if n==4 else amber)
    label(x,y-1,str(n),int(r*1.3),'#ffffff',True)
label(74,72,'同樣走兩步，分在哪一支會有差嗎？',53,ink,True,'lm')
label(76,153,'兩邊都從四度點出發。走兩步後都會遇到 18 次度數 4、2 次度數 6。差別在於兩個 6 是否走過同一個鄰居。',30,muted,False,'lm')
line(76,213,1884,213)
line(980,256,980,930,'#d5dcdd',2)
for j,rows in enumerate([[[4,4,4,6]]*2+[[4]*6]*2,[[4]*4]*2+[[4]*6,[4]*4+[6,6]]]):
    off=55+j*955
    label(off+440,278,['兩個 6 分在不同支','兩個 6 落在同一支'][j],40,ink,True)
    label(off+72,360,'起點',26,muted)
    label(off+228,360,'第一步',26,muted)
    label(off+512,360,'第二步的終點度數',26,muted)
    label(off+803,360,'各支總和',26,muted)
    sy=570
    for i,row in enumerate(rows):
        y=427+96*i;x=off+228
        line(off+72,sy,x,y,'#a4b8c5',4);line(x,y,off+680,y,'#d3dcdc',3)
        pt(x,y,len(row),26)
        for l,n in enumerate(row):pt(off+338+68*l,y,n,22)
        label(off+803,y,str(sum(row)),37,ink,True)
    dot(off+72,sy,34,ink);label(off+72,sy-2,'4',40,'#ffffff',True)
    line(off+35,784,off+847,784)
    label(off+440,835,'T  =  18 × 4² + 2 × 6²  =  360',34,muted,True)
    label(off+440,907,'J  =  '+' + '.join(str(sum(t))+'²' for t in rows)+'  =  '+str(sum(sum(t)**2 for t in rows)),37,cyan if not j else amber,True)
label(980,1011,'這兩種鄰域都出現在正五邊形的化簡圖。圖中按走法計次，折返或到達同一點都保留。',28,muted)
im=im.resize((W,H),Image.Resampling.LANCZOS)
im.save(sys.argv[1] if len(sys.argv)>1 else 'Pentagon-branch.png')
if '--preview' in sys.argv: im.resize((980,535),Image.Resampling.LANCZOS).save('mini.png')
