// usage: node turn.mjs url outdir frames
const [,, url, outdir, N] = process.argv;
import { spawn } from "node:child_process"; import { writeFileSync, mkdirSync } from "node:fs";
mkdirSync(outdir,{recursive:true});
const chrome = spawn("/Applications/Google Chrome.app/Contents/MacOS/Google Chrome",["--headless=new","--remote-debugging-port=9340","--use-angle=swiftshader","--enable-unsafe-swiftshader","--ignore-gpu-blocklist",`--user-data-dir=${process.env.TMPDIR}cdp-turn`,"about:blank"],{stdio:"ignore"});
const sleep=ms=>new Promise(r=>setTimeout(r,ms));
let ws; for(let i=0;i<40;i++){try{const t=await(await fetch("http://127.0.0.1:9340/json")).json();const p=t.find(x=>x.type==="page");if(p){ws=new WebSocket(p.webSocketDebuggerUrl);break;}}catch{}await sleep(250);}
await new Promise(r=>ws.onopen=r); let id=0;const pend={};ws.onmessage=e=>{const m=JSON.parse(e.data);if(m.id&&pend[m.id]){pend[m.id](m.result);delete pend[m.id];}};
const send=(method,params={})=>new Promise(r=>{const i=++id;pend[i]=r;ws.send(JSON.stringify({id:i,method,params}));});
await send("Emulation.setDeviceMetricsOverride",{width:600,height:600,deviceScaleFactor:1.5,mobile:false});
await send("Emulation.setDefaultBackgroundColorOverride",{color:{r:0,g:0,b:0,a:0}});
await send("Page.enable"); await send("Page.navigate",{url});
for(let i=0;i<60;i++){const r=await send("Runtime.evaluate",{expression:"document.getElementById('mv')?.loaded===true",returnByValue:true}); if(r.result.value) break; await sleep(500);}
await sleep(1500);
const n=+N;
for(let k=0;k<n;k++){
  const az=(k*360/n).toFixed(3);
  await send("Runtime.evaluate",{expression:`(async()=>{const mv=document.getElementById('mv'); mv.cameraOrbit='${az}deg 66deg 108%'; mv.jumpCameraToGoal(); await new Promise(r=>requestAnimationFrame(()=>requestAnimationFrame(r)));})()`,awaitPromise:true});
  await sleep(120);
  const r=await send("Page.captureScreenshot",{format:"png",clip:{x:0,y:0,width:600,height:600,scale:1}});
  writeFileSync(`${outdir}/f${String(k).padStart(3,"0")}.png`,Buffer.from(r.data,"base64"));
}
ws.close(); chrome.kill();
