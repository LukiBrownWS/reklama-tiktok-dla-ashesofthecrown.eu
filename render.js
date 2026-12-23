const {chromium}=require('playwright');const N=630,W=4,only=process.argv[2]&&process.argv[2].split(',').map(Number);
(async()=>{await Promise.all([...Array(only?1:W).keys()].map(async w=>{const b=await chromium.launch({args:['--allow-file-access-from-files']});const p=await b.newPage({viewport:{width:1080,height:1920}});p.on('pageerror',e=>{console.error('PAGE',e.message);process.exit(1)});
await p.goto('file://'+process.cwd()+'/film.html');await p.evaluate(()=>window.ready);
const L=only?only.map(s=>Math.round(s*30)):[...Array(N).keys()].filter(i=>Math.floor(i*W/N)==w);
for(const i of L){await p.evaluate(t=>window.draw(t),i/30);await p.screenshot({path:(only?'out/t':'out/f')+String(i).padStart(4,'0')+'.jpg',type:'jpeg',quality:94})}await b.close()}))})().catch(e=>{console.error(e);process.exit(1)});
