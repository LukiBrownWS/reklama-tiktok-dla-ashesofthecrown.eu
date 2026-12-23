svg=open('site/aotc_emblemat_srebro.svg').read().replace('width="512" height="512"','width="620" height="620"').replace('stroke-width="3.6"','id="crack" pathLength="1" stroke-dasharray="1" stroke-dashoffset="1" stroke-width="3.6"')
css=open('fonts.css').read();man=open('clip/man.json').read()
open('film.html','w').write('''<!doctype html><meta charset=utf-8><style>'''+css+'''
*{margin:0;box-sizing:border-box}body{width:1080px;height:1920px;overflow:hidden;background:#1B1712;color:#EADFC6;font-family:Alegreya,serif}
#st,.sc{position:absolute;inset:0;overflow:hidden}.sc{display:none}.bg{position:absolute;inset:-40px;width:1160px;height:2000px}
.win{position:absolute;left:40px;top:215px;width:1000px;height:960px;overflow:hidden;border:5px solid #C9A24E;outline:2px solid #1B1712;outline-offset:-12px;box-shadow:0 0 70px #000}
.win img{position:absolute;inset:0;width:100%;height:100%}
.cap{position:absolute;left:110px;width:860px;top:1215px;text-align:center}
.h{font-family:"Grenze Gotisch";font-weight:700;font-size:136px;line-height:1.0;text-shadow:0 5px 0 #000a,0 0 40px #000}
.big{font-size:230px;color:#fff3d6}.r{color:#E8604F}.s{font-weight:700;font-size:58px;line-height:1.2;margin-top:18px;text-shadow:0 3px 12px #000}
.tag{position:absolute;left:60px;top:170px;background:#B0352A;font-weight:700;font-size:38px;padding:8px 24px}
#flash{position:absolute;inset:0;background:#fff2cf;opacity:0}#em,#gr{position:absolute;inset:0}#gr{background:url(clip/grain.png);opacity:.07;mix-blend-mode:overlay}
#par{position:absolute;left:70px;top:300px;width:940px;height:1130px;background:radial-gradient(#EFE4CA,#D8C69E);color:#2A2018;padding:80px 75px;box-shadow:0 0 90px #000;transform:rotate(-1.2deg)}
#par .d{font-family:"Grenze Gotisch";color:#B0352A;font-size:74px}#par p{font-size:78px;line-height:1.22;font-weight:500;margin-top:28px}#par #nie{font-weight:700;color:#B0352A;font-size:100px}
#stamp{position:absolute;left:55px;bottom:55px;width:830px;text-align:center;border:9px solid #B0352A;color:#B0352A;font-family:"Grenze Gotisch";font-size:98px;line-height:1;padding:24px 10px 32px}
#coin{position:absolute;left:230px;top:190px;width:620px;height:620px}#coin svg{overflow:visible;filter:drop-shadow(0 20px 30px #000)}
.btn{display:inline-block;background:#B0352A;border:3px solid #C9A24E;font-weight:700;font-size:62px;padding:16px 50px}
</style><div id=st>
<div class=sc id=clip><img class=bg id=bg><div class=win><img id=im></div><div class=cap><div class=h id=h></div><div class=s id=s></div></div></div>
<div class=sc id=arm><img class=bg id=armi src=clip/arm.jpg style="inset:0;width:1080px;height:1920px"><div style="position:absolute;inset:0;background:linear-gradient(#0009,#0000 25%,#0000 48%,#000c 80%)"></div><div class=tag>machiny oblężnicze: w testach</div><div class=cap style="top:1330px"><div class=h>Albo weź go <span class=r>siłą.</span></div></div></div>
<div class=sc id=kron><img class=bg src=clip/end.jpg><div id=par><div class=d>XV października 1403</div><p id=p1></p><p id=nie>Nie oddał.</p><div id=stamp>Ktoś zawsze pamięta.</div></div></div>
<div class=sc id=end><img class=bg src=clip/end.jpg><div id=coin>'''+svg+'''</div><div class=cap id=e1 style="top:840px"><div class=h style="font-size:106px;white-space:nowrap"><span class=r>A</span>shes of the <span class=r>C</span>rown</div><div class=s style="margin-top:14px">Historyczny roleplay w KCD2 na PC</div></div>
<div class=cap id=e2 style="top:1105px"><div class=s style="color:#E2BE6C;font-size:62px">Rekord: 387 graczy naraz</div></div><div class=cap id=e3 style="top:1245px"><div class=btn>Discord: link w bio</div><div class=s style="font-size:32px;font-weight:500;margin-top:30px">Projekt społeczności, niezwiązany z Warhorse Studios</div></div></div>
<canvas id=em width=1080 height=1920></canvas><div id=flash></div><div id=gr></div></div><script>
const M='''+man+''',$=i=>document.getElementById(i),I={},cl=(x,a=0,b=1)=>Math.min(b,Math.max(a,x)),out=x=>1-Math.pow(1-cl(x),3);
const T="Mikuláš przysiągł przed strażą oddać wóz do niedzieli.";
const S=[['raid',0,2.5,'Biją <span class=r>dzwony.</span>',''],['kh',2.5,5,'Czechy, 1403.','Zaczynasz bez herbu i bez długów.'],['kuj',5,6,'Kuj.',1],['rab',6,7,'Rąb.',1],['kop',7,8,'Kop.',1],['low',8,9.5,'Łów.',1]];
window.ready=(async()=>{for(const n in M){for(let i=0;i<M[n];i++){const m=new Image;m.src=`clip/${n}_${i}.jpg`;await m.decode();I[n+i]=m}const b=new Image;b.src=`clip/${n}_bg.jpg`;await b.decode();I[n+'b']=b}
for(const f of ['700 50px "Grenze Gotisch"','500 50px Alegreya','700 50px Alegreya','700 11px "Cormorant Unicase"'])await document.fonts.load(f,'ASHES:OF+ąćęłńóśźżáš');await Promise.all([...document.images].filter(i=>i.src).map(i=>i.decode()))})();
function pop(e,x){e.style.opacity=cl(x*4);e.style.transform=`scale(${1+.35*(1-out(x*4))})`}
window.draw=async t=>{for(const e of document.querySelectorAll('.sc'))e.style.display='none';let sh=0,fl=0;const f=Math.round(t*30);
const c=S.find(s=>t>=s[1]&&t<s[2]);
if(c){const[n,a,b,h,s]=c,u=(t-a)/(b-a);$('clip').style.display='block';const i=n=='raid'?(t<1?Math.floor(t*14):Math.min(46,29+Math.floor((t-1)/1.5*18))):Math.min(M[n]-1,Math.floor(u*M[n]));$('im').src=I[n+i].src;$('bg').src=I[n+'b'].src;await Promise.all([$('im').decode(),$('bg').decode()]);
$('im').style.transform=`scale(${1.02+.07*u})`;$('h').className='h'+(s===1?' big':'');let hh=h;if(n=='raid'&&t>=1)hh='Nadciągają <span class=r>Kumani.</span>';$('h').innerHTML=hh;$('s').innerHTML=s===1?'Zarób na chleb.':s;pop($('h'),n=='raid'&&t>=1?t-1:t-a+(n=='raid'?.2:0));$('s').style.opacity=s===1?1:cl((t-a-.5)*4);if(a)fl=.55*(1-cl((t-a)*7));if(s===1)sh=10*(1-cl((t-a)*5))}
else if(t<12.5){$('arm').style.display='block';const u=t-9.5;$('armi').style.transform=`scale(${1.02+.03*u})`;pop($('arm').querySelector('.h'),u);if(u<.15)fl=.5-u*3;if(u>2){fl=1-cl((u-2)*1.7)*.75;sh=38*(1-cl((u-2)*1.8))}}
else if(t<16.5){$('kron').style.display='block';const u=t-12.5;fl=.25*(1-cl(u*4));$('p1').innerHTML=T.slice(0,Math.floor(cl(u/1.4)*T.length))+'<span style="opacity:0">'+T.slice(Math.floor(cl(u/1.4)*T.length))+'</span>';$('nie').style.opacity=cl((u-1.6)*8);const k=u-2.3;$('stamp').style.opacity=cl(k*12);$('stamp').style.transform=`rotate(-4deg) scale(${1+1.2*(1-out(k*6))})`;if(k>.1)sh=16*(1-cl((k-.1)*5))}
else{$('end').style.display='block';const u=t-16.5;$('coin').style.transform=`translateY(${-900*(1-out(u*2.2))}px) rotate(${-50*(1-out(u*2.2))}deg)`;document.getElementById('crack').setAttribute('stroke-dashoffset',1-cl((u-.6)*5));if(u>.6)sh=14*(1-cl((u-.6)*5));pop($('e1'),u-.8);pop($('e2'),u-1.5);pop($('e3'),u-2.1)}
$('st').style.transform=sh>.2?`translate(${Math.sin(f*2.7)*sh}px,${Math.cos(f*3.9)*sh}px) scale(1.03)`:'';$('flash').style.opacity=cl(fl);$('gr').style.backgroundPosition=`${f*137%540}px ${f*211%540}px`;
const g=$('em').getContext('2d');g.clearRect(0,0,1080,1920);for(let i=0;i<46;i++){const r=k=>{const x=Math.sin(i*k)*43758.5;return x-Math.floor(x)},v=90+r(3.1)*190,y=1940-((t*v+r(7.7)*2000)%2000),x=r(12.9)*1080+Math.sin(t*2+i)*28;g.fillStyle=`rgba(255,${130+r(5)*70|0},60,${.25+.5*r(9)})`;g.beginPath();g.arc(x,y,1.5+r(4)*3.5,0,7);g.fill()}
}</script>''')
