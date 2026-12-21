from PIL import Image, ImageDraw, ImageFont, ImageOps
from pathlib import Path
import base64,io,math,wave,subprocess as sp
import numpy as np
S='bakery-cost-20261221';W,H=720,1280;FPS=24
Y='#FFE06A';B='#1547B5';K='#20282E';P='#FFFEF6';G='#D8E6FF';D='#243C74'
for folder in ['reels','covers','qc']:Path(folder).mkdir(exist_ok=True)
im=Image.open(io.BytesIO(base64.b64decode(Path('assets/'+S+'.jpg.b64').read_text()))).convert('RGB')
w,h=im.size
photos=[im.crop((x*w//2+2,y*h//2+2,(x+1)*w//2-2,(y+1)*h//2-2)) for y in range(2) for x in range(2)]
F='/usr/share/fonts/truetype/dejavu/'
fonts={}
def font(n,b=True):
    key=n,b
    if key not in fonts:fonts[key]=ImageFont.truetype(F+('DejaVuSans-Bold.ttf' if b else 'DejaVuSans.ttf'),n)
    return fonts[key]
def text(d,x,y,s,n,c=K,b=True,maxw=608,anchor='la'):
    while d.textlength(s,font=font(n,b))>maxw:n-=1
    d.text((x,y),s,font=font(n,b),fill=c,anchor=anchor)
def lines(d,x,y,ss,n,c=K,b=True,gap=None,maxw=608):
    for s in ss:
        text(d,x,y,s,n,c,b,maxw);y+=gap or n+11
def photo(im,i,box,t=0,center=(.5,.5)):
    x,y,w,h=box;z=1.015+min(t*.009,.045);ww,hh=round(w*z),round(h*z)
    raw=ImageOps.fit(photos[i],(ww,hh),centering=center)
    im.paste(raw.crop(((ww-w)//2,(hh-h)//2,(ww-w)//2+w,(hh-h)//2+h)),(x,y))
def header(d,i='',bg=Y):
    d.rectangle((45,102,675,153),fill=bg)
    text(d,62,112,'ARTELLI DIGITAL',23,K if bg==Y else P)
    if i:text(d,654,112,i,20,K if bg==Y else P,True,175,'ra')
def note(d,s,c=K):
    text(d,57,1083,s,19,c,False)
def frame(i,t):
    out=Image.new('RGB',(W,H),P);d=ImageDraw.Draw(out)
    if i==0:
        photo(out,0,(0,0,W,720),t,center=(.49,.32));d=ImageDraw.Draw(out)
        d.rectangle((0,700,W,H),fill=Y)
        text(d,57,721,'ARTELLI DIGITAL  •  BAKERY TIP',23,K)
        lines(d,57,777,['₹100 sale is NOT','₹100 profit.'],59,K,gap=77)
        text(d,57,955,'Check your real costs.',35,K)
        note(d,'AI-generated illustrative scenario')
    elif i==1:
        header(d,'EXAMPLE');d.rectangle((0,178,W,672),fill=B)
        photo(out,2,(55,205,610,430),t);d=ImageDraw.Draw(out)
        text(d,57,716,'A cake slice sells for',40,K)
        text(d,57,786,'₹100',107,B)
        note(d,'Hypothetical amounts • AI illustration')
    elif i==2:
        header(d,'COST 1');photo(out,1,(0,178,W,505),t);d=ImageDraw.Draw(out)
        d.rectangle((0,683,W,H),fill=Y)
        text(d,57,731,'Ingredients',52,K);text(d,57,803,'− ₹40',97,B)
        text(d,57,949,'Flour, butter, sugar, etc.',32,K,False)
        note(d,'Hypothetical example • AI illustration')
    elif i==3:
        header(d,'COST 2 + 3');text(d,57,205,'Other direct costs',47,B)
        # Original icon sketches and price rows, no fake brand UI.
        d.rounded_rectangle((54,303,666,505),radius=18,fill=G)
        d.polygon([(91,377),(155,348),(218,377),(154,412)],outline=B,fill=Y)
        d.polygon([(91,377),(154,412),(154,461),(91,426)],outline=B,fill='#F4C84D')
        d.polygon([(154,412),(218,377),(218,426),(154,461)],outline=B,fill='#E9B840')
        text(d,257,356,'Packaging',35,K);text(d,257,412,'− ₹10',44,B)
        d.rounded_rectangle((54,531,666,733),radius=18,fill=G)
        d.ellipse((107,574,201,668),outline=B,width=7)
        d.line((154,620,154,593),fill=B,width=6);d.line((154,620,175,637),fill=B,width=6)
        text(d,257,579,'Direct labour',35,K);text(d,257,635,'− ₹15',44,B)
        text(d,57,841,'Total direct costs: ₹65',43,K)
        note(d,'Hypothetical amounts')
    elif i==4:
        header(d,'DO THE MATH');photo(out,3,(0,178,W,380),t);d=ImageDraw.Draw(out)
        d.rectangle((0,558,W,H),fill=B)
        text(d,57,617,'₹100 − ₹65',61,P)
        text(d,57,702,'= ₹35',108,Y)
        text(d,57,854,'Left after these direct costs.',33,P,False)
        note(d,'Hypothetical calculation • AI illustration',P)
    elif i==5:
        header(d,'IMPORTANT');d.rectangle((0,180,W,1086),fill=Y)
        lines(d,57,233,['₹35 is still NOT','your final profit.'],57,K,gap=73)
        d.line((57,420,663,420),fill=K,width=3)
        for j,(s,sub) in enumerate([('Rent',''),('Electricity',''),('Waste & other expenses','')]):
            y=472+j*124
            d.ellipse((64,y+17,88,y+41),fill=B);text(d,111,y,s,37,K,True,535)
        lines(d,57,891,['Allocate a share of these','costs per slice.'],38,K,False,gap=51)
    elif i==6:
        header(d,'SAVE THIS');d.rectangle((0,180,W,1080),fill=B)
        text(d,57,240,'Price with confidence.',45,Y)
        for j,s in enumerate(['Record every cost.','Check what’s left.','Review your price.']):
            y=370+j*175
            d.rounded_rectangle((57,y,106,y+48),radius=8,fill=Y)
            text(d,81,y+5,str(j+1),29,B,True,42,'ma')
            text(d,124,y+4,s,43,P,True,525)
        text(d,57,975,'Save this for your business.',30,Y)
    else:
        d.rectangle((0,0,W,H),fill=K);d.rectangle((43,187,677,1092),outline=Y,width=3)
        d.rectangle((80,302,640,462),fill=Y)
        text(d,360,330,'ARTELLI DIGITAL',50,K,True,535,'ma')
        text(d,360,524,'Grow your business.',38,P,True,565,'ma')
        text(d,360,658,'artellidigital.com',43,P,True,560,'ma')
        text(d,360,749,'info@artellidigital.com',33,P,True,560,'ma')
        text(d,360,842,'+91 7760111184',43,Y,True,560,'ma')
        return out
    return out
# Distinct cover: full bleed upper portrait, solid bright yellow editorial headline below.
cover=Image.new('RGB',(W,H),Y);photo(cover,0,(0,0,W,705),0,center=(.49,.32));d=ImageDraw.Draw(cover)
d.rectangle((0,690,W,H),fill=Y)
text(d,57,710,'ARTELLI DIGITAL  •  BAKERY TIP',23,K)
lines(d,57,760,['₹100 sale ≠','₹100 profit'],62,K,gap=78)
text(d,57,955,'A simple bakery example',33,B)
text(d,57,1080,'artellidigital.com',26,K)
cover.resize((1080,1920),Image.Resampling.LANCZOS).save('covers/'+S+'.jpg',quality=94)
dur=[4,4,4,5,5,5,4,6];total=sum(dur)
# New 110 BPM soft original instrumental, bright piano-like tones with offbeat bass and light shaker.
sr=44100;tt=np.arange(sr*total)/sr;a=np.zeros_like(tt);step=.48
rng=np.random.default_rng(212026)
progression=[[220,261.63,329.63],[174.61,220,261.63],[196,246.94,293.66],[208,261.63,311.13]]
for k in range(math.ceil(total/step)):
    onset=k*step;ch=progression[(k//4)%4]
    ix=(tt>=onset)&(tt<onset+.46);u=tt[ix]-onset
    melody=ch[[0,2,1,2,0,1,2,1][k%8]]*2
    env=np.minimum(1,u/.018)*np.exp(-u*4.3)
    a[ix]+=(.09*np.sin(2*np.pi*melody*u)+.028*np.sin(2*np.pi*melody*2*u)+.014*np.sin(2*np.pi*melody*3*u))*env
    a[ix]+=.09*np.sin(2*np.pi*ch[0]/2*u)*np.minimum(1,u/.03)*np.exp(-u*4)
    if k%4 in [0,2]: a[ix]+=.06*np.sin(2*np.pi*(48*u+1.1*(1-np.exp(-u*24))))*np.exp(-u*17)
    if k%2==1:a[ix]+=.029*rng.normal(0,1,len(u))*np.exp(-u*30)*np.minimum(1,u/.003)
    j=(tt>=onset+.24)&(tt<onset+.45);v=tt[j]-onset-.24
    a[j]+=.03*np.sin(2*np.pi*ch[1]*v)*np.exp(-v*9)*np.minimum(1,v/.012)
a*=np.minimum(1,np.minimum(tt/.12,(total-tt)/.25))
wav='/tmp/'+S+'.wav'
with wave.open(wav,'wb') as x:x.setparams((1,2,sr,0,'NONE','not compressed'));x.writeframes((np.clip(a,-.95,.95)*32767).astype('<i2').tobytes())
p=sp.Popen(['ffmpeg','-y','-v','error','-f','rawvideo','-pixel_format','rgb24','-video_size',f'{W}x{H}','-framerate',str(FPS),'-i','-','-i',wav,'-c:v','libx264','-threads','4','-preset','veryfast','-crf','24','-pix_fmt','yuv420p','-c:a','aac','-b:a','128k','-movflags','+faststart','-shortest','reels/'+S+'.mp4'],stdin=sp.PIPE)
for i,duration in enumerate(dur):
    for n in range(duration*FPS):p.stdin.write(frame(i,n/FPS).tobytes())
p.stdin.close();assert p.wait()==0
