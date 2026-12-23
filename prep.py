from PIL import Image,ImageFilter,ImageEnhance
import json,random
L=Image.LANCZOS
def fin(im,w,h):
    im=im.resize((w,h),L).filter(ImageFilter.UnsharpMask(3,70,2));return ImageEnhance.Contrast(im).enhance(1.08)
def bg(im,name):
    b=im.resize((108,192)).filter(ImageFilter.GaussianBlur(7)).resize((540,960),Image.BICUBIC)
    ImageEnhance.Brightness(b).enhance(.38).save(f'clip/{name}_bg.jpg',quality=88)
# name:(file,first,last,x centre start,x centre end) crop 312x300 -> 1000x960
C={'raid':('gra-najazd-2026-10-21',14,60,400,330),'kuj':('gra-kowalstwo-2026-10-28-nagranie',48,71,330,330),'rab':('gra-wyrab-2026-10-28-nagranie',0,20,330,330),'kop':('gra-gornictwo-2026-10-28-nagranie',28,52,320,320),'low':('gra-lowienie-2026-10-30-nagranie',0,24,320,320)}
man={}
for n,(f,a,b,x0,x1) in C.items():
    im=Image.open(f'site/{f}.webp')
    for i,k in enumerate(range(a,b+1)):
        im.seek(k);t=im.convert('RGB');cx=x0+(x1-x0)*i/(b-a);l=int(cx-156)
        c=t.crop((l,28,l+312,328));fin(c,1000,960).save(f'clip/{n}_{i}.jpg',quality=93)
        if i==(b-a)//2: bg(c,n)
    man[n]=b-a+1
k=Image.open('site/gra-wprowadzenie-2026-10-27.webp').convert('RGB');c=k.crop((385,82,895,572));fin(c,1000,960).save('clip/kh_0.jpg',quality=93);bg(c,'kh');man['kh']=1
m=Image.open('site/gra-machina-2026-10-24.webp').convert('RGB').crop((467,45,813,660));fin(m,1080,1920).save('clip/arm.jpg',quality=93)
p=Image.open('site/tlo-palisada.webp').convert('RGB');w=int(1050*9/16);p=p.crop((1290-w//2,0,1290-w//2+w,1050));ImageEnhance.Brightness(p.resize((1080,1920),L)).enhance(.45).save('clip/end.jpg',quality=92)
random.seed(1);g=Image.frombytes('L',(540,540),bytes(random.randrange(256) for _ in range(540*540)));g.save('clip/grain.png')
json.dump(man,open('clip/man.json','w'));print(man)
