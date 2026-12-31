// uso: node video.mjs <carpeta_temporal> <fps> <duracion> n1,n2,...   Exporta cuadros de escenas.html (una carpeta por escena)
import {spawn} from 'node:child_process';import fs from 'node:fs';import path from 'node:path';import {pathToFileURL} from 'node:url';
const [,,o,fps,dur,lista]=process.argv,out=path.resolve(o),TABS=+process.env.TABS||4;fs.mkdirSync(out,{recursive:true});const base=pathToFileURL(path.join(import.meta.dirname,'escenas.html')).href;
const e=spawn('C:/Program Files (x86)/Microsoft/Edge/Application/msedge.exe',['--headless=new','--remote-debugging-port=0','--user-data-dir='+path.join(out,'perfil'),'--no-first-run','--hide-scrollbars','--window-size=1920,1080','about:blank'],{stdio:['ignore','ignore','pipe']});
const u=await new Promise((ok,no)=>{let b='';e.stderr.on('data',d=>{b+=d;const m=b.match(/ws:\/\/\S+/);if(m)ok(m[0])});setTimeout(()=>no(Error('Edge no respondio')),20000)});
const ws=new WebSocket(u);await new Promise(r=>ws.onopen=r);let id=0;const pend=new Map();
ws.onmessage=m=>{const d=JSON.parse(m.data);if(pend.has(d.id)){const [ok,no]=pend.get(d.id);pend.delete(d.id);d.error?no(Error(d.error.message)):ok(d.result)}};
const cmd=(method,params={},sessionId)=>new Promise((ok,no)=>{pend.set(++id,[ok,no]);ws.send(JSON.stringify({id,method,params,sessionId}))});let err=0;
try{for(const n of lista.split(',')){const t0=Date.now(),dir=path.join(out,String(n).padStart(2,'0'));fs.mkdirSync(dir,{recursive:true});const N=Math.round(fps*dur);let sig=0;
 await Promise.all([...Array(Math.min(TABS,N))].map(async()=>{const {targetId}=await cmd('Target.createTarget',{url:base+'?n='+n,newWindow:true}),{sessionId:s}=await cmd('Target.attachToTarget',{targetId,flatten:true});
  await cmd('Emulation.setDeviceMetricsOverride',{width:1920,height:1080,deviceScaleFactor:1,mobile:false},s);
  for(let k=0;;k++){const r=await cmd('Runtime.evaluate',{expression:'document.readyState=="complete"&&typeof render=="function"&&!!document.querySelector("svg")'},s);if(r.result.value)break;if(k>100)throw Error('no carga '+n);await new Promise(r=>setTimeout(r,50))}
  while(sig<N){const i=sig++,r=await cmd('Runtime.evaluate',{expression:`render(${i/fps})`},s);if(r.exceptionDetails)throw Error(n+': '+r.exceptionDetails.exception.description);
   const {data}=await cmd('Page.captureScreenshot',{format:'jpeg',quality:94},s);fs.writeFileSync(path.join(dir,`c${String(i).padStart(4,'0')}.jpg`),Buffer.from(data,'base64'))}
  await cmd('Target.closeTarget',{targetId})}));console.log('escena',n,N,'cuadros',((Date.now()-t0)/1000).toFixed(1)+'s')}}catch(x){console.error(x.message);err=1}finally{await cmd('Browser.close').catch(()=>{})}
process.exit(err);
