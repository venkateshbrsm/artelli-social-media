from PIL import Image,ImageDraw,ImageFont,ImageOps
import numpy as np, subprocess as sp, math, wave, base64, io, os
W,H=720,1280; FPS=24
SLATE='#24304A'; LIME='#C4F36A'; PEARL='#F7F8FC'; INK='#111A2B'
stem='google-whatsapp-20261218'
os.makedirs('reels',exist_ok=True);os.makedirs('covers',exist_ok=True);os.makedirs('qc',exist_ok=True)
sheet=Image.open(io.BytesIO(base64.b64decode(open(f'assets/{stem}.jpg.b64').read()))).convert('RGB')
sw,sh=sheet.size; photos=[sheet.crop((x*sw//2,y*sh//2,(x+1)*sw//2,(y+1)*sh//2)) for y in range(2) for x in range(2)]
fdir='/usr/share/fonts/truetype/dejavu/'
def font(n,b=True): return ImageFont.truetype(fdir+('DejaVuSans-Bold.ttf' if b else 'DejaVuSans.ttf'),n)
def center(d,y,s,size,fill,maxw=590):
    while d.textlength(s,font=font(size))>maxw: size-=1
    d.text((W/2,y),s,font=font(size),fill=fill,anchor='mt')
def lines(d,items,y,size,fill,step=None):
    for line in items:
        center(d,y,line,size,fill)
        y+=step or size+14
def photo(im,idx,t,ph=490):
    src=photos[idx]; zoom=1.02+min(0.085,t*0.013)
    iw,ih=map(int,(W*zoom,ph*zoom))
    img=ImageOps.fit(src,(iw,ih),centering=(0.49,0.48))
    x=(iw-W)//2;y=(ih-ph)//2
    im.paste(img.crop((x,y,x+W,y+ph)),(0,165))
def mock(d,rows,active,t,y=682):
    # Original schematic UI: intentionally not a pixel copy.
    for j,r in enumerate(rows):
        xx=74+j*195; fill=LIME if j==active else PEARL
        d.rounded_rectangle((xx,y,xx+180,y+56),radius=12,fill=fill)
        d.text((xx+90,y+28),r,font=font(21),fill=INK,anchor='mm')
    if active>=0:
        cx=74+active*195+90
        rad=5+int(4*(1+math.sin(t*5)))
        d.ellipse((cx-rad,y+66-rad,cx+rad,y+66+rad),outline=LIME,width=3)
dur=[4,7,8,7,7,6,6]; starts=np.cumsum([0]+dur[:-1]); total=sum(dur)
def frame(i,t):
    im=Image.new('RGB',(W,H),SLATE);d=ImageDraw.Draw(im)
    if i==6:
        d.rectangle((60,179,660,1100),outline=LIME,width=3)
        center(d,328,'ARTELLI DIGITAL',54,LIME)
        center(d,412,'Digital growth for your business',29,PEARL)
        center(d,580,'artellidigital.com',40,PEARL)
        center(d,668,'info@artellidigital.com',33,PEARL)
        center(d,757,'+91 7760111184',42,PEARL)
        center(d,947,'Websites  •  Marketing  •  Automation',23,LIME)
        return im
    d.text((55,104),'ARTELLI DIGITAL',font=font(28),fill=LIME)
    d.text((665,104),'BUSINESS TIP',font=font(21),anchor='ra',fill=PEARL)
    photo(im,[0,1,2,2,2,3][i],t)
    d=ImageDraw.Draw(im)
    d.rectangle((0,650,W,658),fill=LIME)
    if i==0:
        lines(d,['Can customers WhatsApp','you from Google?'],715,47,PEARL,65)
        center(d,900,'Here is how to check.',29,LIME)
    elif i==1:
        lines(d,['Let customers message','your shop directly.'],720,43,PEARL,59)
        lines(d,['Only available to eligible','Google Business Profiles.'],875,30,LIME,43)
    elif i==2:
        mock(d,['Edit profile','Contact','Chat'],min(2,int(t/2.5)),t)
        lines(d,['Sign in to your Business Profile.','Open Edit profile, then','Contact and Chat.'],796,34,PEARL,49)
        center(d,1003,'If Chat is available',25,LIME)
    elif i==3:
        d.rounded_rectangle((70,690,650,770),radius=15,fill=PEARL)
        d.text((100,714),'Chat option',font=font(22,False),fill=INK)
        d.rounded_rectangle((398,702,629,757),radius=12,fill=LIME)
        d.text((513,730),'WhatsApp',font=font(24),fill=INK,anchor='mm')
        lines(d,['Choose WhatsApp.','Paste your click-to-chat link.'],822,40,PEARL,58)
        center(d,977,'Illustrative settings',23,LIME)
    elif i==4:
        d.rounded_rectangle((56,690,664,768),radius=12,fill=LIME)
        center(d,707,'wa.me/91YOURNUMBER',38,INK)
        lines(d,['Replace YOURNUMBER with','your 10-digit Indian mobile number.'],814,34,PEARL,54)
        center(d,984,'No + sign or spaces.',27,LIME)
    elif i==5:
        lines(d,['Save your changes.','Test your listing as a customer.'],732,40,PEARL,61)
        center(d,907,'Can you open a WhatsApp chat?',30,LIME)
    d.line((55,1080,665,1080),fill='#50617E',width=5)
    d.line((55,1080,55+int(610*(starts[i]+t)/total),1080),fill=LIME,width=5)
    d.text((55,1100),'AI-generated illustrative scenario',font=font(19,False),fill='#D7DEEA')
    return im
cover=Image.new('RGB',(W,H),SLATE); d=ImageDraw.Draw(cover)
d.text((58,108),'ARTELLI DIGITAL',font=font(31),fill=LIME)
photo(cover,0,0,ph=560); d=ImageDraw.Draw(cover)
d.rectangle((0,725,720,734),fill=LIME)
lines(d,['Google to WhatsApp?','Add a chat link'],776,49,PEARL,65)
center(d,946,'For eligible Business Profiles',30,LIME)
center(d,1080,'artellidigital.com',26,PEARL)
cover.resize((1080,1920),Image.Resampling.LANCZOS).save(f'covers/{stem}.jpg',quality=94)
# Original instrumental synth, with kick, chord/bass and bright pluck; no voice.
sr=44100; t=np.arange(sr*total)/sr; a=np.zeros_like(t)
for k in range(math.ceil(total/.4)):
    ix=(t>=k*.4)&(t<(k+1)*.4); u=t[ix]-k*.4
    freq=[261.63,329.63,392,440,293.66,349.23,440,392][k%8]
    a[ix]+=.13*np.sin(2*np.pi*freq*u)*np.exp(-7*u)+.035*np.sin(2*np.pi*freq*2*u)*np.exp(-9*u)
    if k%2==0: a[ix]+=.14*np.sin(2*np.pi*(55*u+2*(1-np.exp(-35*u))))*np.exp(-14*u)
    a[ix]+=.037*np.sin(2*np.pi*(freq/2)*u)*np.exp(-4*u)
a*=np.minimum(1,np.minimum(t/.15,(total-t)/.4))
with wave.open('/tmp/artelli-20261218.wav','wb') as w:
    w.setparams((1,2,sr,0,'NONE','not compressed'));w.writeframes((a*32767).astype('<i2').tobytes())
p=sp.Popen(['ffmpeg','-y','-v','error','-f','rawvideo','-pixel_format','rgb24','-video_size',f'{W}x{H}','-framerate',str(FPS),'-i','-','-i','/tmp/artelli-20261218.wav','-c:v','libx264','-threads','4','-preset','veryfast','-crf','24','-pix_fmt','yuv420p','-c:a','aac','-b:a','128k','-movflags','+faststart','-shortest',f'reels/{stem}.mp4'],stdin=sp.PIPE)
for i,duration in enumerate(dur):
    for n in range(duration*FPS):
        p.stdin.write(frame(i,n/FPS).tobytes())
p.stdin.close(); assert p.wait()==0
# Decode actual produced video, not source stills, into individual inspection frames.
montage=Image.new('RGB',(360*4,640*2),'#222222')
for i,duration in enumerate(dur):
    ts=float(starts[i]+duration/2)
    dest=f'qc/{stem}-{i+1}.jpg'
    sp.run(['ffmpeg','-y','-v','error','-ss',str(ts),'-i',f'reels/{stem}.mp4','-frames:v','1','-q:v','2',dest],check=True)
    montage.paste(Image.open(dest).resize((360,640)),((i%4)*360,(i//4)*640))
montage.paste(Image.open(f'covers/{stem}.jpg').resize((360,640)),(3*360,640))
montage.save(f'qc/{stem}-contact-sheet.jpg',quality=91)
sp.run(['ffprobe','-v','error','-show_entries','format=duration:stream=codec_name,width,height','-of','json',f'reels/{stem}.mp4'],check=True)
