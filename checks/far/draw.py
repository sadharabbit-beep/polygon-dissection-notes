"""Draw the three late contacts at their exact relative positions. Needs Pillow.
The mathematical verifiers do not import this file or any graphics library.
"""
from contacts import parameters,Q,depth,certs,path,root
from math import pi,sin,cos,sqrt
from cmath import exp
from PIL import Image,ImageDraw,ImageFont
from pathlib import Path
import sys
scale=2
W,H=2010,914
paper='#faf9f6';ink='#142e42';gray='#566b7d';teal='#007f73';red='#c33e19';dim='#b6c5cb';blue='#204eb0'
im=Image.new('RGB',(W*scale,H*scale),paper)
g=ImageDraw.Draw(im)
def font(n,b=False):
    return ImageFont.truetype('msjhbd.ttc' if b else 'msjh.ttc',size=round(n*scale))
def label(x,y,t,n,c=ink,b=False,a='mm'):
    g.text((x*scale,y*scale),t,fill=c,font=font(n,b),anchor=a)
def dot(c,r,color):
    x,y=c
    g.ellipse([(scale*(x-r),scale*(y-r)),(scale*(x+r),scale*(y+r))],fill=color)
def line(a,b,c,w):
    g.line([tuple(s*scale for s in v) for v in (a,b)],fill=c,width=int(w*scale))
def pt(z):return (z.real*scale,z.imag*scale)
phi=(1+sqrt(5))/2
z=exp(2j*pi/5)
s=sin(pi/5)
def val(p):return p[0]+p[1]*phi
label(58,67,'同一個四步終點，為什麼第 47 級多走一步？',49,ink,True,'lm')
label(60,137,'從藍點出發。若三條路抵住的三條邊，其內法線環繞原點，整組路徑就搬不進更小的同向五邊形。',30,gray,False,'lm')
line((57,188),(1953,188),'#ced7d9',2)
for panel,i in enumerate([46,47,48]):
    x0,y0=355+650*panel,533
    b=val(parameters[i][0]);a=b/2
    R=227
    dy=[val(p) for p in depth(Q[i])]
    Y=sum(dy[k]*z**k for k in range(5))*s*s*.4
    def uv(u):
        v=u*(1j*R/a)
        return x0+v.real,y0-v.imag
    def xy(m):
        return uv(Y+1j*s*sum(w*z**j for j,w in enumerate(m)))
    def corner(j):return uv(a*z**j)
    if panel:line((x0-325,227),(x0-325,836),'#d6dfe0',2)
    label(x0,244,f'第 {i} 級',37,ink,True)
    g.polygon([(x*scale,y*scale) for x,y in map(corner,range(5))],fill='#ffffff')
    for j in range(5):
        c=(red if i==47 and j==2 else teal) if j in certs[i] else dim
        line(corner(j+2),corner(j+3),c,6 if j in certs[i] else 3)
        k=uv(-a*z**j*(cos(pi/5)+.145))
        label(*k,str(j),27,gray if j not in certs[i] else c,True)
    filled=set()
    for j,word in certs[i].items():
        places=list(path(root,word))
        for l,(a0,b0) in enumerate(zip(places,places[1:]),1):
            A,B=xy(a0),xy(b0);c=red if l==7 else teal
            line(A,B,c,7 if l==7 else 4)
            filled.add(a0);filled.add(b0)
    for v in filled:dot(xy(v),4,teal)
    for j,word in certs[i].items():
        places=list(path(root,word));c=red if len(places)==8 else teal
        dot(xy(places[-1]),12,'white');dot(xy(places[-1]),9,c)
    dot(xy(root),15,'white');dot(xy(root),11,blue)
    label(x0,801,'第七步才碰到邊 2' if i==47 else '六步內碰到邊 0、1、3',31,red if i==47 else teal,True)
label(1005,878,'邊上的數字是編號。每個小點代表走完一步，紅色線段是第七步。圖中只畫出一組能固定尺度的路徑。',25,gray)
out=Path(sys.argv[1] if len(sys.argv)>1 else 'Pentagon-far.png')
im=im.resize((W,H),Image.Resampling.LANCZOS);im.save(out)
if '--preview' in sys.argv:im.resize((1120,509),Image.Resampling.LANCZOS).save('preview.png')
