from PIL import Image, ImageDraw, ImageFont, ImageOps
import os, math, base64, io, wave, subprocess as sp
import numpy as np
from pathlib import Path
S='pagespeed-20261220'; W,H=720,1280; FPS=24
C='#FFF2DF'; T='#083E3F'; R='#AD4933'; INK='#142D2D'; M='#D9E6DA'; WHITE='#FFFFFF'
for f in ['reels','covers','qc']: Path(f).mkdir(exist_ok=True)
img=Image.open(io.BytesIO(base64.b64decode(Path('assets/'+S+'.jpg.b64').read_text()))).convert('RGB')
iw,ih=img.size; photos=[img.crop((x*iw//2+2,y*ih//2+2,(x+1)*iw//2-2,(y+1)*ih//2-2)) for y in range(2) for x in range(2)]
F='/usr/share/fonts/truetype/dejavu/'
def f(n,b=True): return ImageFont.truetype(F+('DejaVuSans-Bold.ttf' if b else 'DejaVuSans.ttf'),n)
def text(d,x,y,s,n,color=INK,b=True,maxw=580,anchor='la'):
    while d.textlength(s,font=f(n,b))>maxw: n-=1
    d.text((x,y),s,font=f(n,b),fill=color,anchor=anchor)
def lines(d,x,y,ss,n,color=INK,b=True,gap=None,maxw=580):
    for s in ss:
        text(d,x,y,s,n,color,b,maxw);y+=gap or n+12
def photo(im,i,box,t=0,center=(.5,.48)):
    x,y,w,h=box; z=1.015+min(t*.012,.05); ww,hh=round(w*z),round(h*z)
    p=ImageOps.fit(photos[i],(ww,hh),centering=center)
    im.paste(p.crop(((ww-w)//2,(hh-h)//2,(ww-w)//2+w,(hh-h)//2+h)),(x,y))
def header(d):
    text(d,54,112,'ARTELLI DIGITAL',25,T)
def foot(d,ai=True):
    if ai: text(d,54,1090,'AI-generated illustrative scenario',19,T,False)
def frame(i,t):
    im=Image.new('RGB',(W,H),C); d=ImageDraw.Draw(im); header(d)
    if i==0:
        lines(d,54,174,['Is your website','too slow?'],56,T,gap=70)
        photo(im,0,(0,354,720,620),t,center=(.48,.36));d=ImageDraw.Draw(im)
        d.rectangle((0,974,W,1280),fill=C)
        text(d,54,1000,'Check it for free.',42,R)
        foot(d)
    elif i==1:
        photo(im,1,(0,150,720,460),t); d=ImageDraw.Draw(im)
        d.rectangle((0,610,W,1280),fill=T)
        lines(d,54,684,['Slow pages can','lose customers.'],51,C,gap=70)
        text(d,54,975,'Test your mobile site.',31,'#F6CFAB')
        text(d,54,1090,'AI-generated illustrative scenario',19,C,False)
    elif i==2:
        lines(d,54,180,['Open this free','Google tool.'],51,T,gap=67)
        photo(im,2,(65,344,590,346),t);d=ImageDraw.Draw(im)
        d.rounded_rectangle((54,720,666,806),radius=15,fill=WHITE,outline=T,width=3)
        text(d,79,738,'pagespeed.web.dev',39,T)
        text(d,54,838,'Enter your website address.',35,T,False)
        d.rounded_rectangle((54,920,330,1000),radius=12,fill=R)
        text(d,192,940,'Analyze',36,WHITE,True,230,'ma')
        if t>2: d.ellipse((316,962,338,984),outline=T,width=4)
        foot(d)
    elif i==3:
        lines(d,54,175,['Choose Mobile.','Check Performance.'],49,T,gap=64)
        d.rounded_rectangle((54,340,666,876),radius=22,fill=WHITE,outline=T,width=3)
        d.rounded_rectangle((78,367,322,438),radius=10,fill=T)
        text(d,200,386,'Mobile',28,C,True,200,'ma');text(d,475,386,'Desktop',28,T,False,200,'ma')
        d.arc((214,470,506,762),start=145,end=395,fill='#D5DDD6',width=26)
        d.arc((214,470,506,762),start=145,end=145+min(195,int(t*85)),fill=R,width=26)
        text(d,360,578,'Performance',28,T,True,330,'ma')
        text(d,360,655,'Example report',23,T,False,300,'ma')
        text(d,54,918,'It shows what is slowing',35,T,False)
        text(d,54,963,'your page down.',35,T,False)
        text(d,54,1090,'Illustrative report, not a real score.',19,T,False)
    elif i==4:
        lines(d,54,175,['Look at the','suggested fixes.'],51,T,gap=66)
        # A distinct explanatory graphic—not a claim of actual measured savings.
        d.rounded_rectangle((65,350,655,840),radius=20,fill=WHITE,outline=T,width=3)
        text(d,92,385,'Example: large images',32,T)
        for j,(label,ww,hh) in enumerate([('Large',190,142),('Smaller',110,82)]):
            x=115+j*290;y=480
            d.rectangle((x,y,x+ww,y+hh),fill=M,outline=T,width=4)
            d.polygon([(x+10,y+hh-10),(x+ww*.5,y+hh*.27),(x+ww-10,y+hh-10)],fill=R)
            text(d,x,y+160,label,25,T,True,225)
        d.line((325,550,383,550),fill=R,width=8)
        d.polygon([(383,550),(366,539),(366,561)],fill=R)
        text(d,92,750,'Compress photos.',28,T,True,540)
        lines(d,54,912,['Ask your developer','to fix them.'],33,T,False,gap=46)
        text(d,54,1090,'If flagged in your report.',19,T,False)
    elif i==5:
        photo(im,3,(0,153,720,510),t);d=ImageDraw.Draw(im)
        lines(d,54,719,['Run the test again','after making fixes.'],47,T,gap=66)
        text(d,54,916,'Save this free tool.',37,R);foot(d)
    else:
        d.rectangle((0,0,W,H),fill=T);d.rectangle((47,184,673,1096),outline='#F0C5A4',width=3)
        text(d,360,332,'ARTELLI',68,C,True,580,'ma')
        text(d,360,422,'DIGITAL',68,C,True,580,'ma')
        text(d,360,536,'Build a better website.',34,'#F0C5A4',True,570,'ma')
        text(d,360,678,'artellidigital.com',39,C,True,560,'ma')
        text(d,360,765,'info@artellidigital.com',32,C,True,560,'ma')
        text(d,360,850,'+91 7760111184',42,C,True,560,'ma')
        return im
    return im
# Original cover: bold headline above an editorial photo; no repeated previous layout.
cover=Image.new('RGB',(W,H),C);d=ImageDraw.Draw(cover);header(d)
lines(d,54,205,['Is your website','too slow?'],57,T,gap=75)
text(d,54,390,'Free speed test',37,R)
photo(cover,0,(0,495,720,560),0,center=(.5,.35));d=ImageDraw.Draw(cover)
text(d,54,1090,'pagespeed.web.dev',27,T)
cover.resize((1080,1920),Image.Resampling.LANCZOS).save('covers/'+S+'.jpg',quality=94)
dur=[4,4,5,5,5,4,6]; total=sum(dur)
# Fresh original bossa-like instrumental: syncopated bass, bell/marimba melody, soft brushes.
sr=44100; tt=np.arange(total*sr)/sr; a=np.zeros_like(tt); beat=.48
rng=np.random.default_rng(20261220)
chords=[[196,246.94,293.66],[164.81,207.65,246.94],[174.61,220,261.63],[146.83,185,220]]
for k in range(math.ceil(total/beat)):
    onset=k*beat; chord=chords[(k//4)%4]; ids=(tt>=onset)&(tt<onset+.46);u=tt[ids]-onset
    n=chord[(k+int(k%3==0))%3]*2
    env=np.minimum(1,u/.008)*np.exp(-u*7)
    a[ids]+=(.115*np.sin(2*np.pi*n*u)+.038*np.sin(2*np.pi*2.01*n*u)+.02*np.sin(2*np.pi*3*n*u))*env
    a[ids]+=.12*np.sin(2*np.pi*chord[0]/2*u)*np.minimum(1,u/.02)*np.exp(-u*4.3)
    if k%2==0: a[ids]+=.06*np.sin(2*np.pi*(65*u+1.1*(1-np.exp(-u*27))))*np.exp(-u*20)
    a[ids]+=.022*rng.normal(0,1,len(u))*np.exp(-u*36)*np.minimum(1,u/.003)
    off=onset+.25; j=(tt>=off)&(tt<off+.2); v=tt[j]-off
    a[j]+=.035*np.sin(2*np.pi*chord[1]*v)*np.exp(-v*12)*np.minimum(1,v/.01)
a*=np.minimum(1,np.minimum(tt/.12,(total-tt)/.25))
wav='/tmp/'+S+'.wav'
with wave.open(wav,'wb') as q:
    q.setparams((1,2,sr,0,'NONE','not compressed'));q.writeframes((np.clip(a,-.95,.95)*32767).astype('<i2').tobytes())
p=sp.Popen(['ffmpeg','-y','-v','error','-f','rawvideo','-pixel_format','rgb24','-video_size',f'{W}x{H}','-framerate',str(FPS),'-i','-','-i',wav,'-c:v','libx264','-threads','4','-preset','veryfast','-crf','24','-pix_fmt','yuv420p','-c:a','aac','-b:a','128k','-movflags','+faststart','-shortest','reels/'+S+'.mp4'],stdin=sp.PIPE)
for i,duration in enumerate(dur):
    for n in range(duration*FPS):p.stdin.write(frame(i,n/FPS).tobytes())
p.stdin.close();assert p.wait()==0
