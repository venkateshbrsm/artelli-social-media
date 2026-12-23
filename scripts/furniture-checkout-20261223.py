from PIL import Image,ImageDraw,ImageFont,ImageOps
import numpy as np, wave, subprocess, math, os
from pathlib import Path
W,H=720,1280; FPS=24; DUR=35
INK="#25221F"; PEACH="#FFB28D"; PAPER="#F9E8DB"; DARK="#443931"; MINT="#BEE5CE"; WHITE="#FFFFFF"
tag="furniture-checkout-20261223"
scene=Image.open("assets/"+tag+".jpg").convert("RGB"); sw,sh=scene.size
photos=[scene.crop((x*sw//2,y*sh//2,(x+1)*sw//2,(y+1)*sh//2)) for y in range(2) for x in range(2)]
def font(s,b=True):return ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-'+('Bold' if b else 'Book')+'.ttf' if b else '/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',s)
def tx(d,p,s,size=36,fill=WHITE,b=True,anchor=None):
 f=font(size,b); d.text(p,s,font=f,fill=fill,anchor=anchor)
def lines(d,x,y,ss,size=48,col=WHITE,gap=12):
 for i,s in enumerate(ss):
  assert d.textlength(s,font=font(size))<650,(s,size)
  tx(d,(x,y+i*(size+gap)),s,size,col)
def photo(im,n,box,progress=0):
 x,y,w,h=box; z=1+.055*min(1,progress); src=ImageOps.fit(photos[n],(int(w*z),int(h*z)),centering=(.5,.5)); ox=(src.width-w)//2; oy=(src.height-h)//2; im.paste(src.crop((ox,oy,ox+w,oy+h)),(x,y))
def base():
 im=Image.new('RGB',(W,H),INK);d=ImageDraw.Draw(im)
 tx(d,(42,105),'ARTELLI DIGITAL',24,PEACH)
 tx(d,(42,1083),'Illustrative scenario • AI images',20,PAPER,False)
 return im,d
def label(d,i):
 d.rectangle((42,160,92,166),fill=PEACH)
 tx(d,(105,145),i,22,PEACH)
def panel(d,xy,fill=PAPER):d.rounded_rectangle(xy,18,fill=fill)
def frame(t):
 im,d=base()
 if t<4:
  photo(im,0,(0,165,720,590),t/4);d=ImageDraw.Draw(im)
  d.rectangle((0,735,720,1065),fill=INK)
  lines(d,42,765,['₹14,999 sofa.','Why did she leave?'],55)
  tx(d,(44,965),'A website shopping story',27,PEACH,False)
 elif t<9:
  label(d,'THE PROBLEM')
  photo(im,1,(42,203,637,340),(t-4)/5);d=ImageDraw.Draw(im)
  panel(d,(70,505,650,786))
  tx(d,(95,530),'Sofa',31,INK);tx(d,(593,530),'₹14,999',34,INK,anchor='ra')
  if t>=5.8:
   d.rectangle((90,589,630,661),fill='#F7C9B6');tx(d,(104,608),'Delivery added',30,INK);tx(d,(593,608),'₹1,200',34,INK,anchor='ra')
   tx(d,(95,701),'Total',32,INK);tx(d,(593,701),'₹16,199',36,INK,anchor='ra')
  else:tx(d,(95,616),'Delivery: unknown',32,DARK)
  lines(d,42,826,['A delivery fee appears','only at checkout.'],43)
  tx(d,(42,1004),'Example prices',23,PEACH,False)
 elif t<14:
  label(d,'FIX 01  •  PRICE')
  photo(im,1,(0,205,720,472),(t-9)/5);d=ImageDraw.Draw(im)
  d.rectangle((0,651,720,803),fill=PEACH)
  tx(d,(42,675),'₹14,999',55,INK);tx(d,(42,744),'+ ₹1,200 delivery',31,INK)
  if t>=11.2:
   d.ellipse((600,680,664,744),fill=INK);tx(d,(632,712),'✓',37,MINT,anchor='mm')
  lines(d,42,836,['Show delivery charges','beside the product price.'],39)
 elif t<19:
  label(d,'FIX 02  •  DELIVERY')
  photo(im,2,(42,201,637,400),(t-14)/5);d=ImageDraw.Draw(im)
  panel(d,(92,570,628,783));tx(d,(117,592),'Check your delivery PIN code',28,INK)
  d.rounded_rectangle((117,641,600,702),8,outline=DARK,width=3)
  tx(d,(140,653),'560001' if t>=15.6 else 'Enter PIN code',32,INK)
  if t>=16.9:tx(d,(119,722),'✓ Delivery available',27,'#26613C')
  lines(d,42,829,['Let her check delivery','using her PIN code.'],43)
 elif t<24:
  label(d,'FIX 03  •  TOTAL')
  photo(im,1,(42,215,230,205),(t-19)/5);d=ImageDraw.Draw(im)
  tx(d,(294,238),'Two-seat sofa',30,WHITE);tx(d,(294,288),'Review order',25,PEACH,False)
  panel(d,(42,453,678,843))
  for y,a,b in [(483,'Sofa','₹14,999'),(552,'Delivery','₹1,200')]:
   tx(d,(70,y),a,31,INK);tx(d,(593,y),b,34,INK,anchor='ra')
  d.line((70,619,650,619),fill=DARK,width=2)
  tx(d,(70,640),'Total',39,INK);tx(d,(593,640),'₹16,199',43,INK,anchor='ra')
  if t>=21:
   d.rectangle((70,725,650,808),fill=INK);tx(d,(360,766),'Continue to payment',29,PAPER,anchor='mm')
  lines(d,42,886,['Show the full total','before she pays.'],46)
 elif t<29:
  photo(im,3,(0,165,720,620),(t-24)/5);d=ImageDraw.Draw(im)
  d.rectangle((0,765,720,1064),fill=INK)
  lines(d,42,803,['No surprises.','She can decide with','confidence.'],48)
 else:
  im=Image.new('RGB',(W,H),PEACH);d=ImageDraw.Draw(im)
  d.rectangle((42,220,678,1000),fill=INK)
  tx(d,(360,327),'ARTELLI',72,PAPER,anchor='mm')
  tx(d,(360,407),'DIGITAL',72,PAPER,anchor='mm')
  d.line((100,465,620,465),fill=PEACH,width=3)
  tx(d,(360,550),'Build a clearer website.',34,PEACH,anchor='mm')
  tx(d,(360,675),'artellidigital.com',36,WHITE,anchor='mm')
  tx(d,(360,750),'info@artellidigital.com',29,WHITE,anchor='mm')
  tx(d,(360,825),'+91 7760111184',39,WHITE,anchor='mm')
 return im
# custom editorial cover: inset hero + vertically stacked sticker, distinct composition
im=Image.new('RGB',(720,1280),INK);d=ImageDraw.Draw(im)
photo(im,0,(0,0,720,780));d=ImageDraw.Draw(im)
d.rectangle((0,695,720,1280),fill=INK);d.polygon([(0,665),(720,724),(720,778),(0,720)],fill=PEACH)
tx(d,(43,780),'ARTELLI DIGITAL',24,PEACH)
lines(d,43,833,['Why shoppers','leave at checkout'],54)
tx(d,(43,1004),'3 fixes for your website',32,PAPER,False)
tx(d,(43,1080),'artellidigital.com',26,PEACH)
im.resize((1080,1920),Image.Resampling.LANCZOS).save('covers/'+tag+'.jpg',quality=94)
# Original 110 BPM syncopated percussion, marimba melody, warm chord pads and bass.
sr=44100; tt=np.arange(sr*DUR)/sr; audio=np.zeros_like(tt); bpm=110; beat=60/bpm; rng=np.random.default_rng(20261223)
def note(start,duration,freq,amp,kind):
 j=int(start*sr); n=min(int(duration*sr),len(audio)-j)
 if n<=0:return
 u=np.arange(n)/sr
 if kind=='mallet':sig=(np.sin(2*np.pi*freq*u)+.28*np.sin(2*np.pi*freq*3*u))*np.exp(-5.5*u)
 elif kind=='bass':sig=(np.sin(2*np.pi*freq*u)+.2*np.sin(2*np.pi*freq*2*u))*np.exp(-3*u)
 elif kind=='pad':sig=(np.sin(2*np.pi*freq*u)+.15*np.sin(2*np.pi*freq*2.001*u))*np.sin(np.pi*np.minimum(u/duration,1))**.7
 else:sig=np.sin(2*np.pi*(51*u+2.6*(1-np.exp(-32*u))))*np.exp(-18*u)
 env=np.minimum(1,u/.009)*np.minimum(1,(duration-u)/.028)
 audio[j:j+n]+=amp*sig*env
chords=[[146.83,174.61,220],[130.81,164.81,196],[116.54,146.83,174.61],[110,138.59,164.81]]
mel=[293.66,349.23,440,392,329.63,261.63,293.66,523.25,466.16,349.23,293.66,440,392,277.18,329.63,246.94]
for b in range(math.ceil(DUR/beat)):
 t=b*beat; ch=chords[(b//4)%4]
 if b%4==0:
  for f in ch:note(t,beat*3.98,f,.05,'pad')
 note(t,beat*.82,ch[0]/2,.16,'bass')
 note(t,beat*.55,50,.19,'kick')
 for s in [0.45,0.90]:
  j=int((t+s*beat)*sr); n=min(int(.09*sr),len(audio)-j)
  if n>0:
   u=np.arange(n)/sr; audio[j:j+n]+=.10*rng.normal(0,.45,n)*np.exp(-45*u)
 if b%4!=3: note(t+beat*.27,beat*.64,mel[b%16],.17,'mallet')
 if b%4==3: note(t+beat*.65,beat*.31,mel[(b+5)%16],.14,'mallet')
audio*=np.minimum(1,tt/.15)*np.minimum(1,(DUR-tt)/.35); audio*=.78/max(.78,np.max(np.abs(audio)))
with wave.open('/tmp/furnmusic.wav','wb') as f:
 f.setparams((1,2,sr,0,'NONE','not compressed'));f.writeframes((audio*32767).astype('<i2').tobytes())
p=subprocess.Popen(['ffmpeg','-loglevel','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s','720x1280','-r',str(FPS),'-i','-','-i','/tmp/furnmusic.wav','-c:v','libx264','-threads','4','-preset','veryfast','-crf','26','-pix_fmt','yuv420p','-c:a','aac','-b:a','96k','-movflags','+faststart','-shortest','reels/'+tag+'.mp4'],stdin=subprocess.PIPE)
for n in range(FPS*DUR):p.stdin.write(frame(n/FPS).tobytes())
p.stdin.close();assert p.wait()==0
