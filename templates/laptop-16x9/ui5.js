window.U={};
const I={ // simple line icons
 lock:'<svg width="12" height="13" viewBox="0 0 12 13" style="vertical-align:-1px;margin-right:6px"><rect x="1" y="5.5" width="10" height="7" rx="1.8" fill="#6e6e73"/><path d="M3.3 5.5V4a2.7 2.7 0 0 1 5.4 0v1.5" fill="none" stroke="#6e6e73" stroke-width="1.5"/></svg>',
 sidebar:'<svg class="ti" style="left:84px" viewBox="0 0 24 24"><rect x="3" y="5" width="18" height="14" rx="3" fill="none" stroke="#6e6e73" stroke-width="1.7"/><path d="M9 5v14" stroke="#6e6e73" stroke-width="1.7"/></svg>',
 back:'<svg class="ti" style="left:128px" viewBox="0 0 24 24"><path d="M15 5l-7 7 7 7" fill="none" stroke="#6e6e73" stroke-width="2.1" stroke-linecap="round" stroke-linejoin="round"/></svg>',
 fwd:'<svg class="ti" style="left:160px;opacity:.4" viewBox="0 0 24 24"><path d="M9 5l7 7-7 7" fill="none" stroke="#6e6e73" stroke-width="2.1" stroke-linecap="round" stroke-linejoin="round"/></svg>',
 share:'<svg class="ti" style="left:700px" viewBox="0 0 24 24"><path d="M12 3v12M8 7l4-4 4 4M7 11H5v9h14v-9h-2" fill="none" stroke="#6e6e73" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/></svg>',
 plus:'<svg class="ti" style="left:744px" viewBox="0 0 24 24"><path d="M12 5v14M5 12h14" stroke="#6e6e73" stroke-width="2" stroke-linecap="round"/></svg>',
 tabs:'<svg class="ti" style="left:788px" viewBox="0 0 24 24"><rect x="4" y="7" width="12" height="12" rx="2.5" fill="none" stroke="#6e6e73" stroke-width="1.7"/><path d="M8 4h9a3 3 0 0 1 3 3v9" fill="none" stroke="#6e6e73" stroke-width="1.7"/></svg>',
 reload:'<svg width="14" height="14" viewBox="0 0 24 24"><path d="M19 12a7 7 0 1 1-2.1-5" fill="none" stroke="#6e6e73" stroke-width="2.4" stroke-linecap="round"/><path d="M17.5 3.5v4h-4" fill="none" stroke="#6e6e73" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"/></svg>',
 wifi:'<svg width="16" height="12" viewBox="0 0 16 12" style="vertical-align:-1px"><path d="M1 4.2a10 10 0 0 1 14 0M3.4 6.6a6.5 6.5 0 0 1 9.2 0M5.8 9a3 3 0 0 1 4.4 0" fill="none" stroke="#fff" stroke-width="1.6" stroke-linecap="round"/></svg>',
 batt:'<svg width="24" height="12" viewBox="0 0 24 12" style="vertical-align:-1px"><rect x=".7" y=".7" width="20" height="10.6" rx="3" fill="none" stroke="#fff" stroke-opacity=".7" stroke-width="1.2"/><rect x="2.4" y="2.4" width="14" height="7.2" rx="1.6" fill="#fff"/><rect x="22" y="4" width="1.6" height="4" rx=".8" fill="#fff" fill-opacity=".7"/></svg>',
 cursor:'<svg viewBox="0 0 24 24" width="26" height="26"><path d="M5 2.5l14 8.6-6.3 1.4 3.6 7.1-2.9 1.4-3.5-7.1L5 18.3z" fill="#000" stroke="#fff" stroke-width="1.4" stroke-linejoin="round"/></svg>',
 check:'<svg width="16" height="16" viewBox="0 0 24 24"><path d="M5 12.5l4.5 4.5L19 7.5" fill="none" stroke="#fff" stroke-width="3.2" stroke-linecap="round" stroke-linejoin="round"/></svg>',
 tickR:'<svg width="16" height="11" viewBox="0 0 16 11"><path d="M1 6l3 3L10 2M5.5 6l3 3L14.5 2" fill="none" stroke="#53bdeb" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/></svg>',
 tickG:'<svg width="16" height="11" viewBox="0 0 16 11"><path d="M1 6l3 3L10 2M5.5 6l3 3L14.5 2" fill="none" stroke="#8696a0" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/></svg>',
};
U.I=I;
U.wa=(fill='#fff',size=22)=>`<svg width="${size}" height="${size}" viewBox="0 0 24 24"><path fill="${fill}" d="${WA_PATH}"/></svg>`;
// ---------- camera ----------
U.camAt=(t,kf)=>{const d={x:960,y:540,s:1,cx:960,cy:540};
  const f=o=>Object.assign({},d,o);
  if(t<=kf[0].t) return f(kf[0]);
  for(let i=0;i<kf.length-1;i++){const a=f(kf[i]),b=f(kf[i+1]);
    if(t<=b.t){const k=EIO(P(t,a.t,b.t));const r={};['x','y','s','cx','cy'].forEach(q=>r[q]=a[q]+(b[q]-a[q])*k);return r;}}
  return f(kf[kf.length-1]);};
U.applyCam=(el,c)=>{el.style.transform=`translate(${c.cx}px,${c.cy}px) scale(${c.s}) translate(${-c.x}px,${-c.y}px)`;};
// ---------- MacBook ----------
U.laptop=(parent)=>{parent.insertAdjacentHTML('beforeend',`<div id="lap"><div id="shadow"></div><div id="base"><i></i></div><div id="lid"><div id="notch"><i></i></div><div id="scr"></div></div></div>`);
  return {lap:parent.querySelector('#lap'),scr:parent.querySelector('#scr')};};
// ---------- macOS + Safari ----------
U.desktop=(scr,o={})=>{const app=o.app||'Safari';
  scr.insertAdjacentHTML('beforeend',`<div class="wall"></div>
  <div class="mbar"><span style="left:16px;font-weight:700">${app}</span><span style="left:76px">File</span><span style="left:114px">Edit</span><span style="left:152px">View</span><span style="left:196px">History</span><span style="left:258px">Bookmarks</span><span style="left:336px">Window</span><span style="left:400px">Help</span>
   <span style="right:150px">${I.wifi}</span><span style="right:112px">${I.batt}</span><span style="right:14px">${o.time||'Wed 11:48 PM'}</span></div>
  <div class="win"><div class="tb">
     <div class="tl" style="left:16px;background:#ff5f57"></div><div class="tl" style="left:36px;background:#febc2e"></div><div class="tl" style="left:56px;background:#28c840"></div>
     ${I.sidebar}${I.back}${I.fwd}
     <div class="addr"><span class="u"></span><span style="position:absolute;right:10px;top:10px">${I.reload}</span><div class="pb"></div></div>
     ${I.share}${I.plus}${I.tabs}
   </div><div class="pg"><div class="page"></div></div></div>
  <div class="dock">
    <div class="di" style="background:#fff"><svg viewBox="0 0 24 24"><rect x="3" y="3" width="18" height="18" rx="4" fill="#3f8cff"/><path d="M8 9h.01M16 9h.01M8 15c2.5 2 5.5 2 8 0" stroke="#fff" stroke-width="2" stroke-linecap="round"/></svg></div>
    <div class="di" style="background:linear-gradient(#5ac8fa,#0a84ff)"><svg viewBox="0 0 24 24"><circle cx="12" cy="12" r="8.5" fill="none" stroke="#fff" stroke-width="1.6"/><path d="M15.5 8.5l-2.2 5-4.8 1.9 2.2-5z" fill="#fff"/></svg></div>
    <div class="di" style="background:#25D366">${U.wa('#fff',20)}</div>
    <div class="di" style="background:#fff"><svg viewBox="0 0 24 24"><rect x="4" y="5" width="16" height="15" rx="3" fill="#fff" stroke="#ff3b30" stroke-width="1.5"/><path d="M4 9h16" stroke="#ff3b30" stroke-width="3"/><text x="12" y="18" font-size="7" text-anchor="middle" fill="#111" font-family="Inter">29</text></svg></div>
    <div class="di" style="background:linear-gradient(#a2a2a7,#6e6e73)"><svg viewBox="0 0 24 24"><circle cx="12" cy="12" r="7" fill="none" stroke="#fff" stroke-width="2"/><circle cx="12" cy="12" r="2.5" fill="#fff"/></svg></div>
  </div><div id="glare"></div>`);
  const q=s=>scr.querySelector(s);
  return {win:q('.win'),u:q('.addr .u'),pb:q('.addr .pb'),pg:q('.pg'),page:q('.page'),dock:q('.dock')};};
U.addr=(r,t,o)=>{ // o: text, typeAt (null = already loaded), cps, loadAt, loadDur
  const cps=o.cps||17, la=o.loadAt, ld=o.loadDur||.8;
  if(o.typeAt!=null && t<o.typeAt){r.u.style.left='14px';r.u.style.transform='none';r.u.style.color='#8e8e93';r.u.innerHTML='Search or enter website name';}
  else if(o.typeAt!=null && t<la){const n=Math.floor(clamp((t-o.typeAt)*cps,0,o.text.length));r.u.style.left='14px';r.u.style.transform='none';r.u.style.color='#1d1d1f';
    r.u.innerHTML=o.text.slice(0,n)+`<span class="caret" style="opacity:${(Math.floor(t*3)%2||n<o.text.length)?1:0}"></span>`;}
  else {r.u.style.left='50%';r.u.style.transform='translateX(-50%)';r.u.style.color='#1d1d1f';r.u.innerHTML=I.lock+o.text;}
  const k=E(P(t,la,la+ld)); r.pb.style.width=(k*100)+'%'; r.pb.style.opacity=(t>=la&&t<la+ld+.2)?1:0;};
U.mnotif=(scr,o)=>{scr.insertAdjacentHTML('beforeend',`<div class="mnotif"><div class="ai">${U.wa('#fff',22)}</div><div><b>${o.title}</b><div class="nt">${o.body}</div></div><small>now</small></div>`);return scr.lastElementChild;};
U.notifAnim=(el,t,a,hold=2.4)=>{if(t<a){el.style.opacity=0;return;}const k=E(P(t,a,a+.45)),o=1-E(P(t,a+hold,a+hold+.4));el.style.opacity=Math.min(k,o);el.style.transform=`translateX(${(1-k)*60}px)`;};
U.cursor=(host)=>{host.insertAdjacentHTML('beforeend',`<div class="cur">${I.cursor}</div><div class="ring"></div>`);const r=host.lastElementChild;return {c:r.previousElementSibling,r:r};};
U.moveCursor=(cu,t,kf,a,b,clickAt)=>{placeCursor(cu.c,t,kf,a,b);
  if(clickAt!=null){const l=kf[kf.length-1];ring(cu.r,t,clickAt,l[1],l[2],.5);
    cu.c.style.transform=(t>=clickAt&&t<clickAt+.15)?'scale(.85)':'scale(1)';}};
// ---------- subtitles (karaoke) ----------
U.subs=(host,t,L,END)=>{let k=-1;for(let i=0;i<L.length;i++) if(t>=L[i].s) k=i;
  const pill=host.querySelector('.pill');
  if(k<0||L[k].hide||t>(L[k+1]?L[k+1].s:END+.5)){host.style.opacity=0;return;}
  const line=L[k];
  if(host.dataset.k!=String(k)){host.dataset.k=String(k);
    pill.innerHTML=line.text.split(' ').map(w=>`<span class="w">${w} </span>`).join('');}
  const ws=[...pill.querySelectorAll('.w')];const tot=line.text.replace(/ /g,'').length;let cum=0;
  ws.forEach(w=>{const st=line.s+(line.e-line.s)*cum/tot;cum+=w.textContent.trim().length;
    const nx=line.s+(line.e-line.s)*cum/tot;
    w.style.color= t<st?'rgba(3,23,63,.28)':(t<nx+.05?'#0058F3':'#03173F');});
  const a=E(P(t,line.s-.05,line.s+.25)); const nxs=L[k+1]?L[k+1].s:END+.5; const o=1-E(P(t,nxs-.2,nxs));
  host.style.opacity=Math.min(a,o); host.style.transform=`translateY(${(1-a)*14}px)`;};
// ---------- sites ----------
U.siteHTML=()=>`
<div id="ann" style="position:absolute;left:0;top:0;width:920px;height:34px;background:#0058F3;color:#fff;font-size:14px;font-weight:600;line-height:34px;text-align:center;transform:translateY(-34px)">New: now open on Sundays <span style="opacity:.8;font-weight:500">· Updated today</span></div>
<div id="pc" style="position:absolute;left:0;top:0;width:920px;height:1250px;background:#fff;color:#03173F">
 <div style="position:absolute;left:0;top:0;width:920px;height:64px;border-bottom:1px solid #eef1f6;background:rgba(255,255,255,.96)">
  <div style="position:absolute;left:36px;top:16px;width:32px;height:32px;border-radius:10px;background:#03173F;color:#fff;font-size:13px;font-weight:800;line-height:32px;text-align:center">ES</div>
  <div style="position:absolute;left:78px;top:20px;font-weight:800;font-size:18px;letter-spacing:-.3px">Example Studio</div>
  <div style="position:absolute;left:420px;top:23px;font-size:14px;color:#4a5b76;font-weight:500">Services</div>
  <div style="position:absolute;left:500px;top:23px;font-size:14px;color:#4a5b76;font-weight:500">Gallery</div>
  <div style="position:absolute;left:574px;top:23px;font-size:14px;color:#4a5b76;font-weight:500">Find us</div>
  <div id="bNav" style="position:absolute;left:740px;top:13px;width:144px;height:38px;border-radius:19px;background:#0058F3;color:#fff;font-size:14px;font-weight:700;line-height:38px;text-align:center">Book a visit</div>
 </div>
 <div style="position:absolute;left:36px;top:92px;padding:5px 12px;border-radius:99px;background:#EAF2FF;color:#0058F3;font-size:12px;font-weight:700">Hair salon · Cyprus</div>
 <div id="h1x" style="position:absolute;left:36px;top:126px;width:440px;font-size:44px;font-weight:800;letter-spacing:-1.4px;line-height:1.06">Hair, colour &amp; styling you'll love.</div>
 <div style="position:absolute;left:36px;top:288px;width:420px;font-size:16px;color:#4a5b76;line-height:1.45">Friendly stylists, real results and online booking in seconds.</div>
 <div id="bBook" style="position:absolute;left:36px;top:352px;width:160px;height:48px;border-radius:24px;background:#0058F3;color:#fff;font-weight:700;font-size:15px;line-height:48px;text-align:center;box-shadow:0 8px 20px rgba(0,88,243,.3)">Book a visit</div>
 <div style="position:absolute;left:208px;top:352px;width:130px;height:48px;border-radius:24px;border:2px solid #03173F;font-weight:700;font-size:15px;line-height:44px;text-align:center">Call now</div>
 <div style="position:absolute;left:500px;top:88px;width:384px;height:312px;border-radius:22px;background:url(assets/salon.jpg) center/cover"></div>
 <div style="position:absolute;left:518px;top:330px;width:210px;height:54px;border-radius:14px;background:#fff;box-shadow:0 10px 24px rgba(3,23,63,.18);padding:8px 12px">
   <div style="font-size:11px;color:#4a5b76;font-weight:600"><span style="display:inline-block;width:7px;height:7px;border-radius:50%;background:#22c55e;margin-right:5px"></span>Next free slot</div>
   <div style="font-size:15px;font-weight:800;margin-top:2px">Today, 17:30</div></div>
 <div style="position:absolute;left:36px;top:440px;font-size:26px;font-weight:800;letter-spacing:-.6px">Services</div>
 ${[['Cut','Precise, modern cuts','M6 6l12 12M18 6L6 18'],['Colour','From natural to bold','M12 3c3 4 6 7 6 10a6 6 0 0 1-12 0c0-3 3-6 6-10z'],['Styling','For every occasion','M12 3l2.4 5.6L20 9.5l-4.3 3.8 1.2 5.9L12 16.4l-4.9 2.8 1.2-5.9L4 9.5l5.6-.9z']].map((s,i)=>`
  <div style="position:absolute;left:${36+i*288}px;top:484px;width:270px;height:128px;border-radius:18px;background:#F4F9FF;padding:18px 20px">
   <div style="width:36px;height:36px;border-radius:10px;background:#0058F3;display:flex;align-items:center;justify-content:center"><svg width="20" height="20" viewBox="0 0 24 24"><path d="${s[2]}" fill="none" stroke="#fff" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/></svg></div>
   <div style="font-size:18px;font-weight:800;margin-top:12px">${s[0]}</div><div style="font-size:13px;color:#4a5b76;margin-top:3px">${s[1]}</div></div>`).join('')}
 <div style="position:absolute;left:36px;top:660px;font-size:26px;font-weight:800;letter-spacing:-.6px">Our work</div>
 ${['salon','stylist','colour'].map((p,i)=>`
  <div style="position:absolute;left:${36+i*288}px;top:706px;width:270px;height:200px;border-radius:18px;overflow:hidden;background:#e9edf3">
   <div id="st${i+1}" style="position:absolute;inset:0;background:linear-gradient(135deg,#dfe4ec,#c7ced9)"><div style="position:absolute;left:0;right:0;top:78px;text-align:center;font-size:22px;font-weight:800;letter-spacing:6px;color:rgba(3,23,63,.25);transform:rotate(-12deg)">STOCK PHOTO</div></div>
   <div id="ph${i+1}" style="position:absolute;inset:0;background:url(assets/${p}.jpg) center/cover;opacity:0"></div></div>`).join('')}
 <div style="position:absolute;left:36px;top:950px;font-size:26px;font-weight:800;letter-spacing:-.6px">Find us</div>
 <div style="position:absolute;left:36px;top:996px;width:470px;height:170px;border-radius:18px;overflow:hidden;background:#eef2f7">
   <svg width="470" height="170" viewBox="0 0 470 170"><path d="M0 120 C120 100 200 140 470 90" stroke="#fff" stroke-width="14" fill="none"/><path d="M160 0 L210 170" stroke="#fff" stroke-width="10"/><path d="M0 40 L470 60" stroke="#fff" stroke-width="7"/><path d="M330 0 L300 170" stroke="#fff" stroke-width="7"/><rect x="40" y="62" width="90" height="40" rx="6" fill="#dde5ef"/><rect x="230" y="70" width="60" height="30" rx="6" fill="#dde5ef"/><rect x="360" y="100" width="80" height="50" rx="6" fill="#d4f0dc"/></svg>
   <div id="pin" style="position:absolute;left:220px;top:52px;width:30px;height:30px;border-radius:50% 50% 50% 0;transform:rotate(-45deg);background:#0058F3;box-shadow:0 6px 16px rgba(0,88,243,.45)"><div style="position:absolute;left:9px;top:9px;width:12px;height:12px;border-radius:50%;background:#fff"></div></div></div>
 <div id="contact" style="position:absolute;left:524px;top:996px;width:360px;height:170px;border-radius:18px;background:#03173F;color:#fff;padding:18px 20px">
   <div style="font-size:13px;color:#9fb6e0;font-weight:600"><span style="display:inline-block;width:7px;height:7px;border-radius:50%;background:#22c55e;margin-right:5px"></span>Open today · 9:00 to 19:00</div>
   <div style="font-size:19px;font-weight:800;margin-top:6px">Talk to us in one tap</div>
   <div style="display:flex;gap:8px;margin-top:16px">
    <div style="flex:1;height:40px;border-radius:20px;background:#fff;color:#03173F;font-size:13px;font-weight:700;line-height:40px;text-align:center">Call now</div>
    <div style="flex:1.2;height:40px;border-radius:20px;background:#25D366;color:#fff;font-size:13px;font-weight:700;display:flex;align-items:center;justify-content:center;gap:6px">${U.wa('#fff',16)}WhatsApp</div>
    <div style="flex:1;height:40px;border-radius:20px;background:#0058F3;color:#fff;font-size:13px;font-weight:700;line-height:40px;text-align:center">Book online</div></div></div>
 <div style="position:absolute;left:0;top:1196px;width:920px;height:54px;background:#03173F;color:#fff;font-size:13px;line-height:54px;text-align:center;opacity:.97">Built by the CYWEB team · cywebdev.com</div>
</div>`;
U.oldSiteHTML=()=>`
<div style="position:absolute;inset:0;background:#d9d9d9 repeating-linear-gradient(45deg,#d4d4d4 0 4px,#dcdcdc 4px 8px)">
 <div style="position:absolute;left:80px;top:10px;width:760px;height:600px;background:#fff;border:3px outset #bbb;font-family:'Liberation Serif','Times New Roman',serif;color:#000">
  <div style="background:#000080;color:#ffff00;font-size:28px;font-weight:700;text-align:center;padding:8px 0">Welcome to Example Studio!!!</div>
  <div style="background:#ffff99;color:#cc0000;font-size:13px;padding:3px 8px;white-space:nowrap;overflow:hidden"><span id="mq" style="display:inline-block">*** NEW *** We now do colour!!! *** Call us for more info *** NEW *** We now do colour!!! ***</span></div>
  <div style="font-size:13px;padding:6px 10px"><u style="color:#0000ee">Home</u> | <u style="color:#0000ee">About us</u> | <u style="color:#0000ee">Services</u> | <u style="color:#551a8b">Gallery</u> | <u style="color:#0000ee">Contact</u></div>
  <hr style="margin:2px 8px">
  <div style="display:flex;gap:12px;padding:8px 10px">
   <div style="width:210px;height:150px;flex:none;border:1px solid #888;background:#eee;font-size:11px;color:#555;padding:4px">&#9633; image1.jpg</div>
   <div style="font-size:13px;line-height:1.35">We are a hair salon. We offer hair services, colour and more. For more information please call us during opening hours. We are open most days. Please see the contact page for our phone number and address. Thank you for visiting our website.<br><br><u style="color:#0000ee">Click here</u> to contact us.</div>
  </div>
  <div style="padding:4px 10px;font-size:12px">You are visitor number <span style="font-family:monospace;background:#000;color:#0f0;padding:0 4px">000342</span> &nbsp; Best viewed at 800x600</div>
  <div style="margin:6px 10px;display:inline-block;padding:2px 10px;background:#ddd;border:2px outset #aaa;font-size:12px;font-family:Arial,sans-serif">Contact</div>
 </div>
</div>`;
// ---------- WhatsApp Web (light, current layout) ----------
U.waHTML=()=>`
<div style="position:absolute;inset:0;background:#fff;color:#111b21;font-family:'Inter',sans-serif">
 <div style="position:absolute;left:0;top:0;width:330px;height:444px;border-right:1px solid #e9edef">
  <div style="position:absolute;left:18px;top:14px;font-size:21px;font-weight:700">Chats</div>
  <svg style="position:absolute;left:262px;top:16px" width="20" height="20" viewBox="0 0 24 24"><path d="M4 20l1-4L16 5l3 3L8 19z M14 7l3 3" fill="none" stroke="#54656f" stroke-width="1.8" stroke-linejoin="round"/></svg>
  <svg style="position:absolute;left:296px;top:16px" width="20" height="20" viewBox="0 0 24 24"><circle cx="12" cy="5" r="1.8" fill="#54656f"/><circle cx="12" cy="12" r="1.8" fill="#54656f"/><circle cx="12" cy="19" r="1.8" fill="#54656f"/></svg>
  <div style="position:absolute;left:14px;top:54px;width:302px;height:34px;border-radius:17px;background:#f0f2f5;font-size:13px;line-height:34px;color:#667781;padding-left:38px">Search<svg style="position:absolute;left:12px;top:9px" width="16" height="16" viewBox="0 0 24 24"><circle cx="11" cy="11" r="6.5" fill="none" stroke="#667781" stroke-width="2"/><path d="M16 16l4 4" stroke="#667781" stroke-width="2" stroke-linecap="round"/></svg></div>
  <div style="position:absolute;left:14px;top:98px;display:flex;gap:6px;font-size:12px;font-weight:600">
   <span style="padding:5px 12px;border-radius:14px;background:#d9fdd3;color:#008069">All</span><span style="padding:5px 12px;border-radius:14px;background:#f0f2f5;color:#54656f">Unread</span><span style="padding:5px 12px;border-radius:14px;background:#f0f2f5;color:#54656f">Favourites</span><span style="padding:5px 12px;border-radius:14px;background:#f0f2f5;color:#54656f">Groups</span></div>
  ${[['AM','Andreas M.','Hi, do you have a table for 2 tomorr...','11:48 pm',1,'#0058F3','prev','ptime','pbadge'],['MK','Maria K.','✓✓ See you on Friday','Yesterday',0,'#c2185b'],['NP','Nikos P.','Do you open on Sunday?','Yesterday',0,'#2e7d32'],['EL','Elena S.','✓✓ Thank you so much','Monday',0,'#6a1b9a']].map((c,i)=>`
   <div style="position:absolute;left:0;top:${136+i*68}px;width:330px;height:68px;${i==0?'background:#f0f2f5':''}">
    <div style="position:absolute;left:14px;top:11px;width:46px;height:46px;border-radius:50%;background:${c[5]};color:#fff;font-size:15px;font-weight:700;line-height:46px;text-align:center">${c[0]}</div>
    <div style="position:absolute;left:72px;top:13px;font-size:15px;font-weight:600">${c[1]}</div>
    <div ${c[6]?`id="${c[6]}"`:''} style="position:absolute;left:72px;top:36px;width:200px;font-size:13px;color:#667781;white-space:nowrap;overflow:hidden;text-overflow:ellipsis">${c[2]}</div>
    <div ${c[7]?`id="${c[7]}"`:''} style="position:absolute;right:14px;top:14px;font-size:11px;color:${c[4]?'#1daa61':'#667781'};font-weight:${c[4]?600:400}">${c[3]}</div>
    ${c[4]?`<div id="${c[8]}" style="position:absolute;right:14px;top:36px;width:20px;height:20px;border-radius:50%;background:#25D366;color:#fff;font-size:11px;font-weight:700;line-height:20px;text-align:center">1</div>`:''}
    <div style="position:absolute;left:72px;right:0;bottom:0;height:1px;background:#f0f2f5"></div></div>`).join('')}
 </div>
 <div style="position:absolute;left:330px;top:0;width:590px;height:444px;background:#efeae2;overflow:hidden">
  <div style="position:absolute;inset:0;opacity:.5;background-image:radial-gradient(circle at 10px 10px,rgba(0,0,0,.05) 2px,transparent 2.5px),radial-gradient(circle at 30px 34px,rgba(0,0,0,.04) 3px,transparent 3.5px);background-size:48px 48px"></div>
  <div style="position:absolute;left:0;top:0;width:590px;height:58px;background:#f0f2f5;border-left:1px solid #e9edef">
   <div style="position:absolute;left:14px;top:9px;width:40px;height:40px;border-radius:50%;background:#0058F3;color:#fff;font-size:14px;font-weight:700;line-height:40px;text-align:center">AM</div>
   <div style="position:absolute;left:66px;top:10px;font-size:15px;font-weight:600">Andreas M.</div>
   <div id="status" style="position:absolute;left:66px;top:31px;font-size:12px;color:#667781">online</div>
   <svg style="position:absolute;left:510px;top:19px" width="20" height="20" viewBox="0 0 24 24"><circle cx="11" cy="11" r="6.5" fill="none" stroke="#54656f" stroke-width="2"/><path d="M16 16l4 4" stroke="#54656f" stroke-width="2" stroke-linecap="round"/></svg>
   <svg style="position:absolute;left:550px;top:19px" width="20" height="20" viewBox="0 0 24 24"><circle cx="12" cy="5" r="1.8" fill="#54656f"/><circle cx="12" cy="12" r="1.8" fill="#54656f"/><circle cx="12" cy="19" r="1.8" fill="#54656f"/></svg></div>
  <div id="msgs" style="position:absolute;left:0;top:58px;width:590px;height:324px;padding:10px 40px 12px;display:flex;flex-direction:column;justify-content:flex-end;gap:5px;overflow:hidden">
   <div style="align-self:center;padding:4px 10px;border-radius:7px;background:#fff;font-size:11px;color:#54656f;font-weight:600;margin-bottom:6px;box-shadow:0 1px .5px rgba(11,20,26,.13)">TODAY</div></div>
  <div style="position:absolute;left:0;top:382px;width:590px;height:62px;background:#f0f2f5">
   <svg style="position:absolute;left:16px;top:20px" width="22" height="22" viewBox="0 0 24 24"><path d="M12 5v14M5 12h14" stroke="#54656f" stroke-width="2" stroke-linecap="round"/></svg>
   <div style="position:absolute;left:50px;top:11px;width:484px;height:40px;border-radius:9px;background:#fff;font-size:14px;line-height:40px;color:#667781;padding-left:44px">Type a message<svg style="position:absolute;left:12px;top:10px" width="20" height="20" viewBox="0 0 24 24"><circle cx="12" cy="12" r="9" fill="none" stroke="#54656f" stroke-width="1.8"/><path d="M8.5 14.5c2 2 5 2 7 0" stroke="#54656f" stroke-width="1.8" fill="none" stroke-linecap="round"/><circle cx="9" cy="10" r="1.2" fill="#54656f"/><circle cx="15" cy="10" r="1.2" fill="#54656f"/></svg></div>
   <svg style="position:absolute;left:548px;top:19px" width="24" height="24" viewBox="0 0 24 24"><rect x="9" y="3" width="6" height="11" rx="3" fill="#54656f"/><path d="M6 11a6 6 0 0 0 12 0M12 17v4" stroke="#54656f" stroke-width="1.8" fill="none" stroke-linecap="round"/></svg></div>
 </div>
</div>`;
U.bubble=(id,side,html,time,ticks)=>`<div class="rw ${side}" id="${id}" style="display:none;width:100%;justify-content:${side=='in'?'flex-start':'flex-end'}">
 <div style="position:relative;max-width:340px;padding:6px 9px 5px 10px;border-radius:8px;${side=='in'?'background:#fff;border-top-left-radius:0':'background:#d9fdd3;border-top-right-radius:0'};font-size:15px;line-height:1.35;box-shadow:0 1px .5px rgba(11,20,26,.13)">
  ${html}<span style="float:right;margin:6px 0 -4px 10px;font-size:11px;color:#667781;display:inline-flex;align-items:center;gap:3px">${time}${ticks?`<span class="tk">${I.tickG}</span>`:''}</span></div></div>`;
// ---------- phones ----------
U.mobileSite=(pfx)=>`
<div style="position:relative;width:100%;height:100%;background:#fff;color:#03173F">
 <div style="position:absolute;left:14px;top:12px;width:26px;height:26px;border-radius:8px;background:#03173F;color:#fff;font-size:10px;font-weight:800;line-height:26px;text-align:center">ES</div>
 <div style="position:absolute;left:48px;top:16px;font-size:14px;font-weight:800">Example Studio</div>
 <svg style="position:absolute;right:14px;top:16px" width="20" height="18" viewBox="0 0 20 18"><path d="M2 3h16M2 9h16M2 15h16" stroke="#03173F" stroke-width="2" stroke-linecap="round"/></svg>
 <div style="position:absolute;left:14px;top:50px;right:14px;height:130px;border-radius:14px;background:url(assets/salon.jpg) center/cover"></div>
 <div style="position:absolute;left:14px;top:194px;right:14px;font-size:23px;font-weight:800;letter-spacing:-.6px;line-height:1.08">Hair, colour &amp; styling you'll love.</div>
 <div style="position:absolute;left:14px;top:256px;right:14px;font-size:12px;color:#4a5b76;line-height:1.4">Friendly stylists, real results and online booking in seconds.</div>
 <div id="${pfx}Book" style="position:absolute;left:14px;right:14px;top:300px;height:48px;border-radius:24px;background:#0058F3;color:#fff;font-size:15px;font-weight:700;line-height:48px;text-align:center;box-shadow:0 8px 18px rgba(0,88,243,.3)">Book a visit</div>
 <div id="${pfx}Call" style="position:absolute;left:14px;right:14px;top:358px;height:48px;border-radius:24px;border:2px solid #03173F;font-size:15px;font-weight:700;line-height:44px;text-align:center">Call now</div>
</div>`;
U.android=(host,x,y)=>{host.insertAdjacentHTML('beforeend',`
<div class="phone" id="android" style="position:absolute;left:${x}px;top:${y}px;width:270px;height:560px;border-radius:40px;background:#1b1c1f;padding:8px;box-shadow:0 30px 70px rgba(3,23,63,.3),inset 0 0 0 2px #3a3c42">
 <div style="position:relative;width:254px;height:544px;border-radius:32px;overflow:hidden;background:#fff">
  <div style="position:absolute;left:0;top:0;width:254px;height:28px;font-size:12px;font-weight:600;color:#202124"><span style="position:absolute;left:18px;top:7px">11:48</span>
   <span style="position:absolute;right:16px;top:8px;display:flex;gap:4px;align-items:center"><svg width="12" height="11" viewBox="0 0 12 11"><path d="M1 10L11 1v9z" fill="#202124"/></svg><svg width="17" height="10" viewBox="0 0 24 12"><rect x=".7" y=".7" width="20" height="10.6" rx="2.5" fill="none" stroke="#202124" stroke-width="1.2"/><rect x="2.4" y="2.4" width="13" height="7.2" rx="1.4" fill="#202124"/></svg></span>
   <div style="position:absolute;left:121px;top:8px;width:12px;height:12px;border-radius:50%;background:#111"></div></div>
  <div style="position:absolute;left:0;top:28px;width:254px;height:50px;background:#fff;border-bottom:1px solid #eee">
   <svg style="position:absolute;left:12px;top:15px" width="20" height="20" viewBox="0 0 24 24"><path d="M3 11l9-7 9 7v9h-6v-6H9v6H3z" fill="none" stroke="#5f6368" stroke-width="1.8" stroke-linejoin="round"/></svg>
   <div style="position:absolute;left:40px;top:8px;width:150px;height:34px;border-radius:17px;background:#f1f3f4;font-size:12px;line-height:34px;color:#202124;padding-left:28px;white-space:nowrap;overflow:hidden"><svg style="position:absolute;left:10px;top:11px" width="12" height="12" viewBox="0 0 24 24"><path d="M4 7h10M4 17h6M18 7h2M14 17h6" stroke="#5f6368" stroke-width="2.2" stroke-linecap="round"/><circle cx="16" cy="7" r="2.5" fill="none" stroke="#5f6368" stroke-width="2"/><circle cx="12" cy="17" r="2.5" fill="none" stroke="#5f6368" stroke-width="2"/></svg>examplestudio.com</div>
   <div style="position:absolute;left:200px;top:15px;width:20px;height:20px;border:2px solid #5f6368;border-radius:5px;font-size:11px;font-weight:700;line-height:16px;text-align:center;color:#5f6368">1</div>
   <svg style="position:absolute;left:228px;top:15px" width="20" height="20" viewBox="0 0 24 24"><circle cx="12" cy="5" r="2" fill="#5f6368"/><circle cx="12" cy="12" r="2" fill="#5f6368"/><circle cx="12" cy="19" r="2" fill="#5f6368"/></svg></div>
  <div style="position:absolute;left:0;top:78px;width:254px;height:446px;overflow:hidden">${U.mobileSite('a')}</div>
  <div style="position:absolute;left:0;top:524px;width:254px;height:20px;background:#fff"><div style="position:absolute;left:87px;top:8px;width:80px;height:4px;border-radius:2px;background:#202124"></div></div>
 </div></div>`);return host.querySelector('#android');};
U.iphone=(host,x,y)=>{host.insertAdjacentHTML('beforeend',`
<div class="phone" id="iphone" style="position:absolute;left:${x}px;top:${y}px;width:270px;height:560px;border-radius:48px;background:#121212;padding:9px;box-shadow:0 30px 70px rgba(3,23,63,.3),inset 0 0 0 2px #4a4a4e">
 <div style="position:relative;width:252px;height:542px;border-radius:40px;overflow:hidden;background:#fff">
  <div style="position:absolute;left:83px;top:10px;width:86px;height:25px;border-radius:13px;background:#000;z-index:3"></div>
  <div style="position:absolute;left:0;top:0;width:252px;height:44px;font-size:13px;font-weight:600;color:#000"><span style="position:absolute;left:30px;top:15px">11:48</span>
   <span style="position:absolute;right:22px;top:16px;display:flex;gap:4px;align-items:center"><svg width="16" height="10" viewBox="0 0 16 10"><rect x="0" y="6" width="3" height="4" rx="1" fill="#000"/><rect x="4.3" y="4" width="3" height="6" rx="1" fill="#000"/><rect x="8.6" y="2" width="3" height="8" rx="1" fill="#000"/><rect x="12.9" y="0" width="3" height="10" rx="1" fill="#000"/></svg><svg width="22" height="11" viewBox="0 0 24 12"><rect x=".7" y=".7" width="20" height="10.6" rx="3" fill="none" stroke="#000" stroke-opacity=".5" stroke-width="1.2"/><rect x="2.4" y="2.4" width="15" height="7.2" rx="1.6" fill="#000"/></svg></span></div>
  <div style="position:absolute;left:0;top:44px;width:252px;height:400px;overflow:hidden">${U.mobileSite('i')}</div>
  <div style="position:absolute;left:0;top:444px;width:252px;height:98px;background:rgba(249,249,251,.96);border-top:1px solid #e5e5ea">
   <div style="position:absolute;left:12px;top:8px;width:228px;height:36px;border-radius:12px;background:#fff;box-shadow:0 1px 4px rgba(0,0,0,.12);font-size:13px;line-height:36px;text-align:center;color:#000"><span style="position:absolute;left:10px;font-size:12px;font-weight:600">AA</span>${I.lock}examplestudio.com<span style="position:absolute;right:10px;top:1px">${I.reload}</span></div>
   <div style="position:absolute;left:0;top:52px;width:252px;display:flex;justify-content:space-around">
    ${['M15 5l-7 7 7 7','M9 5l7 7-7 7','M12 3v12M8 7l4-4 4 4M7 11H5v9h14v-9h-2','M5 4h9a4 4 0 0 1 4 4v12l-5-3-5 3V4','M4 7h12v12H4zM8 4h12v12'].map((d,i)=>`<svg width="20" height="20" viewBox="0 0 24 24"><path d="${d}" fill="none" stroke="#0a84ff" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round" opacity="${i==1?.35:1}"/></svg>`).join('')}</div>
   <div style="position:absolute;left:86px;top:86px;width:80px;height:5px;border-radius:3px;background:#000"></div></div>
 </div></div>`);return host.querySelector('#iphone');};
// ---------- professional end card ----------
U.endCard=(host,head)=>{host.insertAdjacentHTML('beforeend',`<div class="endcard" id="ec">
 <div class="lg"><img src="assets/logo.png"><div class="shine"></div></div>
 <div class="bar"></div>
 <div class="head">${head}</div>
 <div class="acts">
  <div class="act" id="ea1"><i><svg width="34" height="34" viewBox="0 0 24 24"><path d="M21 3L3 10.5l7 2.5 2.5 7z M10 13l11-10" fill="none" stroke="#fff" stroke-width="2" stroke-linejoin="round" stroke-linecap="round"/></svg></i>Send us a DM</div>
  <div class="act" id="ea2"><i><svg width="34" height="34" viewBox="0 0 24 24"><path d="M4 5h16v11H9l-5 4z" fill="none" stroke="#fff" stroke-width="2" stroke-linejoin="round"/><circle class="dt" cx="9" cy="10.5" r="1.3" fill="#fff"/><circle class="dt" cx="12" cy="10.5" r="1.3" fill="#fff"/><circle class="dt" cx="15" cy="10.5" r="1.3" fill="#fff"/></svg></i>Leave a comment</div></div>
 <div class="call">We'll contact you.</div>
 </div>`);const ec=host.querySelector('#ec');ec._hl=null;return ec;};
U.endAnim=(ec,t,a,ctaAt)=>{ // a = card start, ctaAt = when the voice says "send us a DM"
  ec.style.opacity=t<a?0:E(P(t,a,a+.35));
  const lg=ec.querySelector('.lg'),k=P(t,a+.1,a+.9);lg.style.opacity=E(k);lg.style.transform=`scale(${.75+.25*EB(k)})`;
  ec.querySelector('.shine').style.backgroundPosition=`${100-E(P(t,a+.9,a+1.8))*100}% 0`;
    ec.querySelector('.bar').style.transform=`scaleX(${E(P(t,a+.8,a+1.3))})`;
  const h=ec.querySelector('.head');if(!ec._hl&&U.letters)ec._hl=U.letters(h);if(ec._hl)U.lettersIn(ec._hl,t,a+.85,.018,.5,34);
  ['ea1','ea2'].forEach((id,i)=>{const e=ec.querySelector('#'+id);const s=ctaAt+i*.45;const kk=P(t,s,s+.5);e.style.opacity=t<s?0:Math.min(1,kk*3);e.style.transform=`translateY(${(1-EB(kk))*40}px) scale(${.9+.1*EB(kk)})`;});
  const plane=ec.querySelector('#ea1 svg');plane.style.transform=`translate(${Math.sin(t*3)*2}px,${-Math.abs(Math.sin(t*3))*2}px)`;
  ec.querySelectorAll('#ea2 .dt').forEach((d,i)=>d.style.opacity=.35+.65*Math.max(0,Math.sin(t*6-i*.9)));
  const c=E(P(t,ctaAt+1.3,ctaAt+1.8));const cl=ec.querySelector('.call');cl.style.opacity=c;cl.style.transform=`translateY(${(1-c)*20}px)`;};

U.ipad=(host,x,y)=>{host.insertAdjacentHTML('beforeend',`
<div class="phone" id="ipad" style="position:absolute;left:${x}px;top:${y}px;width:380px;height:520px;border-radius:30px;background:#141416;padding:12px;box-shadow:0 30px 70px rgba(3,23,63,.28),inset 0 0 0 2px #4a4a4e">
 <div style="position:relative;width:356px;height:496px;border-radius:20px;overflow:hidden;background:#fff">
  <div style="position:absolute;left:0;top:0;width:356px;height:22px;font-size:11px;font-weight:600;color:#000"><span style="position:absolute;left:16px;top:5px">11:48</span><span style="position:absolute;right:14px;top:6px"><svg width="20" height="10" viewBox="0 0 24 12"><rect x=".7" y=".7" width="20" height="10.6" rx="3" fill="none" stroke="#000" stroke-opacity=".5" stroke-width="1.2"/><rect x="2.4" y="2.4" width="15" height="7.2" rx="1.6" fill="#000"/></svg></span></div>
  <div style="position:absolute;left:0;top:22px;width:356px;height:40px;background:#f7f7f9;border-bottom:1px solid #e5e5ea">
   <svg style="position:absolute;left:12px;top:11px" width="18" height="18" viewBox="0 0 24 24"><rect x="3" y="5" width="18" height="14" rx="3" fill="none" stroke="#0a84ff" stroke-width="1.8"/><path d="M9 5v14" stroke="#0a84ff" stroke-width="1.8"/></svg>
   <div style="position:absolute;left:78px;top:7px;width:200px;height:26px;border-radius:8px;background:#e9e9ed;font-size:11px;line-height:26px;text-align:center;color:#000">${I.lock}examplestudio.com</div>
   <svg style="position:absolute;right:12px;top:11px" width="18" height="18" viewBox="0 0 24 24"><path d="M12 5v14M5 12h14" stroke="#0a84ff" stroke-width="2" stroke-linecap="round"/></svg></div>
  <div style="position:absolute;left:0;top:62px;width:356px;height:434px;overflow:hidden">${U.mobileSite('t')}</div>
 </div></div>`);return host.querySelector('#ipad');};
// ================= motion upgrades (v6) =================
// split text into letters (words stay together) for per-letter animation
U.letters=(el)=>{const walk=(node)=>{[...node.childNodes].forEach(n=>{if(n.nodeType===3){const frag=document.createDocumentFragment();
  n.textContent.split(/(\s+)/).forEach(w=>{if(!w)return;if(/^\s+$/.test(w)){frag.appendChild(document.createTextNode(w));return;}
   const ws=document.createElement('span');ws.style.display='inline-block';ws.style.whiteSpace='nowrap';
   [...w].forEach(ch=>{const s=document.createElement('span');s.className='lt';s.textContent=ch;s.style.display='inline-block';s.style.opacity=0;ws.appendChild(s);});frag.appendChild(ws);});
  n.replaceWith(frag);}else if(n.nodeType===1&&!n.classList.contains('mk'))walk(n);});};
  walk(el);el.style.perspective='700px';return [...el.querySelectorAll('.lt')];};
U.lettersIn=(ls,t,a,st=.022,d=.5,dy=70)=>{ls.forEach((s,i)=>{const k=P(t,a+i*st,a+i*st+d),e=E(k);
  s.style.opacity=Math.min(1,k*2.5);s.style.transform=`translateY(${(1-e)*dy}%) rotateX(${(1-e)*-80}deg) scale(${.88+.12*e})`;});};
U.lettersOut=(ls,t,a,st=.01,d=.3)=>{if(t<a)return;ls.forEach((s,i)=>{const k=E(P(t,a+i*st,a+i*st+d));if(k<=0)return;
  s.style.opacity=Math.min(parseFloat(s.style.opacity||1),1-k);s.style.transform=`translateY(${-k*60}%) rotateX(${k*60}deg)`;});};
// marker sweep behind a word: el must contain <span class="mk"></span>
U.mark=(el,t,a,d=.45,color='#fff')=>{const m=el.querySelector('.mk');m.style.transform=`scaleX(${E(P(t,a,a+d))})`;el.style.color=t>a+d*.5?color:'';};
// number counter
U.count=(el,t,a,d,from,to,fmt=(n)=>String(n))=>{const v=Math.round(from+(to-from)*E(P(t,a,a+d)));el.textContent=fmt(v);};
// first-frame punch-in on the whole stage
U.punch=(stage,t,d=.55)=>{const k=E(P(t,0,d));stage.style.transform=k<1?`scale(${1.16-.16*k})`:'none';};
// white flash cut between scenes
U.flashEl=(host)=>{host.insertAdjacentHTML('beforeend','<div class="flash" style="position:absolute;inset:0;background:#fff;opacity:0;pointer-events:none"></div>');return host.lastElementChild;};
U.flash=(el,t,times)=>{let o=0;times.forEach(a=>{if(t>=a&&t<a+.22){const k=P(t,a,a+.22);o=Math.max(o,(k<.3?k/.3:1-(k-.3)/.7)*.85);}});el.style.opacity=o;};
// camera life: idle drift + kicks on beats
U.camLive=(c,t,kicks)=>{let k=0;kicks.forEach(a=>{if(t>=a&&t<a+.7)k+=.028*Math.exp(-(t-a)*6)*Math.sin(Math.min(1,(t-a)/.08)*Math.PI/2);});
  return Object.assign({},c,{x:c.x+Math.sin(t*.37)*9,y:c.y+Math.cos(t*.29)*6,s:c.s*(1+k)});};
// slow 3D orbit for the laptop when it is resting
U.orbit=(t)=>`perspective(2400px) rotateY(${Math.sin(t*.42)*4.5}deg) rotateX(${1.5+Math.sin(t*.31)*1.5}deg)`;
// parallax depth shapes in the background
U.depth=(host,seed=1)=>{const sh=[];const R=i=>(Math.sin((i+seed)*12.9898)*43758.5453)%1;
  for(let i=0;i<14;i++){const r=Math.abs(R(i)),r2=Math.abs(R(i+50)),r3=Math.abs(R(i+99));const kind=i%3;const z=.15+r3*.55;
   const size=kind==0?(40+r*90):(kind==1?(60+r*120):(18+r*26));
   const css=kind==0?`border-radius:50%;background:rgba(${i%2?'0,88,243':'3,23,63'},${.05+z*.06});filter:blur(${2+z*8}px)`:(kind==1?`border-radius:50%;border:2px solid rgba(3,23,63,${.05+z*.08})`:`border-radius:${size*.28}px;border:2px solid rgba(0,88,243,${.12+z*.15});transform-origin:50% 50%`);
   host.insertAdjacentHTML('beforeend',`<div class="dp" style="position:absolute;left:${r*1920}px;top:${r2*1080}px;width:${size}px;height:${size}px;${css}"></div>`);
   sh.push({el:host.lastElementChild,z,ph:r*6.28,sp:.3+r2*.5});}return sh;};
U.depthAnim=(sh,t,c)=>{sh.forEach(o=>{const dx=-(c.x-960)*o.z*.35-(c.s-1)*(o.el.offsetLeft-960)*o.z*.5,dy=-(c.y-540)*o.z*.35+Math.sin(t*o.sp+o.ph)*14;
  o.el.style.transform=`translate(${dx}px,${dy}px) rotate(${t*o.sp*12*(o.z>.4?1:-1)}deg)`;});};
// ================= techniques learned from the reference reel (mixed into our style) =================
// two-word reveal: word 1 sharpens pale->navy, word 2 starts low-right and settles into the line; exit slides up-left (no blur)
U.stagger2=(w1,w2,t,a,exitAt,exitD=.4)=>{const k1=E(P(t,a,a+.28)),k2=E(P(t,a+.12,a+.5)),ex=E(P(t,exitAt,exitAt+exitD));
  const col=k=>{const A=[155,176,230],B=[3,23,63];return `rgb(${A.map((v,i)=>Math.round(v+(B[i]-v)*k)).join(',')})`;};
  [[w1,k1,0,0],[w2,k2,70,30]].forEach(([el,k,dx,dy])=>{el.style.opacity=Math.min(1,k*2.2)*(1-ex);el.style.color=col(k);
   el.style.transform=`translate(${(1-k)*dx-ex*50}px,${(1-k)*dy-ex*28}px)`;});};
// circle (iris) reveal that becomes the whole background
U.iris=(el,t,a,d,cx,cy,out=false)=>{const k=E(P(t,a,a+d));const r=(out?1-k:k)*2300;el.style.clipPath=`circle(${r}px at ${cx}px ${cy}px)`;};
// glassy app icon (white sheen, soft shadow) with a tiny overshoot pop
U.glassIcon=(host,id,inner,c1='#7af0aa',c2='#25D366',c3='#10a64a',size=200)=>{host.insertAdjacentHTML('beforeend',`<div id="${id}" style="position:absolute;width:${size}px;height:${size}px;border-radius:${size*.23}px;background:linear-gradient(145deg,${c1},${c2} 58%,${c3});box-shadow:0 34px 60px rgba(37,211,102,.32),0 0 0 1px rgba(255,255,255,.5) inset,0 2px 0 rgba(255,255,255,.75) inset,0 -14px 24px rgba(0,0,0,.07) inset;display:flex;align-items:center;justify-content:center;opacity:0"><div style="position:absolute;left:0;right:0;top:0;height:46%;border-radius:${size*.23}px ${size*.23}px 60% 60%/${size*.23}px ${size*.23}px 30% 30%;background:linear-gradient(180deg,rgba(255,255,255,.45),rgba(255,255,255,0))"></div>${inner}</div>`);return host.querySelector('#'+id);};
U.iconPop=(el,t,a)=>{const p=P(t,a,a+.55),k=t<a?0:EB(p);el.style.opacity=t<a?0:Math.min(1,p*4);el.style.transform=`scale(${Math.max(0,k)}) rotate(${(1-E(p))*-8}deg)`;};
// thin line that draws itself, with a dot at the head
U.arcDraw=(path,dot,t,a,d)=>{const L=path.getTotalLength(),k=E(P(t,a,a+d));path.style.strokeDasharray=L;path.style.strokeDashoffset=L*(1-k);
  const p=path.getPointAtLength(L*k);dot.setAttribute('cx',p.x);dot.setAttribute('cy',p.y);dot.style.opacity=(k>0&&k<1)?1:0;};
// scan reveal: a soft blue band sweeps down and uncovers the content
U.scan=(page,band,t,a,d,H)=>{const k=E(P(t,a,a+d));page.style.clipPath=`inset(0 0 ${(1-k)*100}% 0)`;band.style.top=(k*H-150)+'px';band.style.opacity=(k>0&&k<1)?1:0;};
// clean white cut (replaces the old pixel-block dissolve, which the owners do not want): a plain white cover fades in, then out
U.pixels=(host,cell)=>{const d=document.createElement('div');d.style.cssText='position:absolute;inset:0;background:#fff;opacity:0';host.appendChild(d);return [{d}];};
U.pixelsAnim=(bl,t,a,m,b)=>{const pin=E(P(t,a,m)),pout=E(P(t,m,b));bl[0].d.style.opacity=t<a?0:(t<m?pin:1-pout);};
// sentence that builds word by word (pale -> dark by age) then zooms out to nothing
U.zoomSentence=(host,words)=>{host.innerHTML=words.map(w=>`<span class="zw" style="display:inline-block;white-space:nowrap">${w}</span>`).join('');return [...host.querySelectorAll('.zw')];};
U.zoomAnim=(host,ws,t,a,step,shrinkAt,shrinkD,endAt)=>{const sk=E(P(t,shrinkAt,shrinkAt+shrinkD)),fo=E(P(t,endAt,endAt+.25));
  const col=k=>{const A=[155,176,230],B=[3,23,63];return `rgb(${A.map((v,i)=>Math.round(v+(B[i]-v)*k)).join(',')})`;};
  ws.forEach((w,i)=>{const s=a+i*step,k=E(P(t,s,s+.32)),age=E(P(t,s+.2,s+.9));w.style.opacity=Math.min(1,k*2.4);
   w.style.transform=`translateY(${(1-k)*22}px)`;w.style.color=col(age);});
  host.style.gap=(60-46*sk)+'px';host.style.transform=`scale(${1.12-1.0*sk})`;host.style.opacity=1-fo;};
// hand pointer cursor (open / fist) like the reference
U.hand=(host)=>{host.insertAdjacentHTML('beforeend',`<div class="hand" style="position:absolute;left:0;top:0;width:34px;height:40px;opacity:0;pointer-events:none;z-index:60;margin:-8px 0 0 -11px">
 <svg class="hp" viewBox="0 0 24 28" width="34" height="40" style="position:absolute;left:0;top:0"><path d="M9 2.6c0-1 .8-1.8 1.8-1.8s1.8.8 1.8 1.8V11l.5-.1c.9-.2 1.8.3 2 1.1.5-.2 1.2-.1 1.6.3.4.3.6.8.6 1.3.8-.1 1.6.4 1.8 1.2l.4 1.8c.5 2.4-.7 4.8-2.9 5.9l-.8.4H11.4c-1 0-1.9-.5-2.5-1.3L5.4 17.2c-.5-.7-.4-1.6.3-2.1.6-.5 1.5-.4 2 .2l1.3 1.5z" fill="#fff" stroke="#111" stroke-width="1.3" stroke-linejoin="round"/><path d="M14 13.4v3.2M16.4 14v3M18.6 15v2.6" stroke="#111" stroke-width="1.1" stroke-linecap="round"/></svg>
 <svg class="hf" viewBox="0 0 24 28" width="34" height="40" style="position:absolute;left:0;top:0;opacity:0"><path d="M5.5 13c0-1.4 1.1-2.4 2.5-2.4h9.4c1.5 0 2.7 1.2 2.7 2.7v3.7c0 3.2-2.5 5.7-5.7 5.7h-3.2c-2.5 0-4.3-1.8-4.3-4.3z" fill="#fff" stroke="#111" stroke-width="1.3"/><path d="M9.6 10.6V9.6c0-.8.6-1.4 1.4-1.4s1.4.6 1.4 1.4v1M14.2 10.6V9.9M9.8 14v3.4M13 14v3.4M16.2 14v3.4" stroke="#111" stroke-width="1.1" fill="none" stroke-linecap="round"/></svg></div><div class="ring"></div>`);
 const r=host.lastElementChild;return {c:r.previousElementSibling,r:r,hp:r.previousElementSibling.querySelector('.hp'),hf:r.previousElementSibling.querySelector('.hf')};};
U.handState=(cu,fist,press)=>{cu.hp.style.opacity=fist?0:1;cu.hf.style.opacity=fist?1:0;cu.c.style.transform=`scale(${press?.84:1})`;};

// ================= GLASS UI kit (from the glass reference reel) =================
// glass panel with a checklist; the active row gets a blue highlight that slides down as the voice moves on
U.glassList=(host,o)=>{const {x,y,w,title,items}=o,h=110+items.length*84;
 host.insertAdjacentHTML('beforeend',`<div class="glass" style="left:${x}px;top:${y}px;width:${w}px;height:${h}px;opacity:0"><div class="gl-title">${title}</div><div class="gl-hl" style="top:100px;opacity:0"></div>
  ${items.map((t,i)=>`<div class="gl-row" style="top:${100+i*84}px;opacity:0"><span class="dot"></span><span>${t}</span></div>`).join('')}</div>`);
 const el=host.lastElementChild;return {el,hl:el.querySelector('.gl-hl'),rows:[...el.querySelectorAll('.gl-row')],n:items.length,x,y};};
// a = time the panel slides in; times[i] = time item i becomes active; outAt = panel leaves
U.glassListAnim=(g,t,a,times,outAt)=>{const k=E(P(t,a,a+.55)),ko=E(P(t,outAt,outAt+.45));
 g.el.style.opacity=k*(1-ko);g.el.style.transform=`translateX(${(1-k)*-160-ko*-160}px)`;
 let idx=-1;times.forEach((tt,i)=>{if(t>=tt)idx=i;});
 g.rows.forEach((r,i)=>{const kr=E(P(t,a+.2+i*.08,a+.6+i*.08));r.style.opacity=kr;r.style.transform=`translateX(${(1-kr)*-30}px)`;
  const act=i==idx,done=i<idx;r.style.color=act?'#0058F3':(done?'#03173F':'#6b7a93');
  const d=r.querySelector('.dot');d.style.background=(act||done)?'#0058F3':'#fff';d.style.borderColor=(act||done)?'#0058F3':'#cdd6e4';d.innerHTML=(act||done)?I.check:'';
  d.style.transform=act?`scale(${1+.18*Math.sin(Math.min(1,P(t,times[i],times[i]+.5))*Math.PI)})`:'scale(1)';});
 if(idx>=0){const prev=Math.max(0,idx-1),m=E(P(t,times[idx],times[idx]+.4));g.hl.style.top=(100+(prev+(idx-prev)*m)*84)+'px';g.hl.style.opacity=Math.min(1,P(t,times[0],times[0]+.3));}
 else g.hl.style.opacity=0;};
// glass prompt bar: plus, typed text, round blue send button
U.glassPill=(host,o)=>{host.insertAdjacentHTML('beforeend',`<div class="gl-pill" style="left:${o.x}px;top:${o.y}px;width:${o.w}px;opacity:0"><span class="plus">+</span><span class="tx"></span><div class="send"><svg width="30" height="30" viewBox="0 0 24 24"><path d="M12 19V5M5.5 11.5L12 5l6.5 6.5" fill="none" stroke="#fff" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/></svg></div></div>`);
 const el=host.lastElementChild;return {el,tx:el.querySelector('.tx'),send:el.querySelector('.send'),text:o.text};};
// in at a, typing from typeAt (cps chars/s), send button pressed at pressAt, out at outAt
U.glassPillAnim=(p,t,a,typeAt,cps,pressAt,outAt)=>{const k=E(P(t,a,a+.45)),ko=E(P(t,outAt,outAt+.35));
 p.el.style.opacity=k*(1-ko);p.el.style.transform=`translateY(${(1-k)*30+ko*-20}px) scale(${.96+.04*k})`;
 p.tx.textContent=p.text.slice(0,Math.floor(clamp((t-typeAt)*cps,0,p.text.length)));
 const pr=t>=pressAt&&t<pressAt+.4?Math.sin(P(t,pressAt,pressAt+.4)*Math.PI):0;p.send.style.transform=`scale(${1-.16*pr})`;p.send.style.boxShadow=pr>0?`0 0 0 ${14*pr}px rgba(0,88,243,.18)`:'';};
// blue tile staircase wave with white icons
U.TILE_ICONS=['<path d="M12 3l2.7 5.6 6.1.9-4.4 4.3 1 6.1L12 17l-5.4 2.9 1-6.1L3.2 9.5l6.1-.9z"/>','<path d="M12 20s-7-4.4-7-10a4 4 0 0 1 7-2.4A4 4 0 0 1 19 10c0 5.6-7 10-7 10z"/>','<path d="M4 11l8-7 8 7v9h-5v-6H9v6H4z"/>','<path d="M7 18a4 4 0 0 1-.6-7.9A5.5 5.5 0 0 1 17 9a4.5 4.5 0 0 1 .5 9z"/>','<path d="M12 21s-6-5.6-6-10.5a6 6 0 0 1 12 0C18 15.4 12 21 12 21z"/><circle cx="12" cy="10.5" r="2.3" fill="#0058F3"/>','<path d="M5 5h14a1 1 0 0 1 1 1v13a1 1 0 0 1-1 1H5a1 1 0 0 1-1-1V6a1 1 0 0 1 1-1zM8 3v4M16 3v4M4 10h16" stroke="#fff" stroke-width="1.8" fill="none"/>','<path d="M5 5h14a2 2 0 0 1 2 2v8a2 2 0 0 1-2 2h-7l-5 4v-4H5a2 2 0 0 1-2-2V7a2 2 0 0 1 2-2z"/>','<path d="M4 8h3l2-3h6l2 3h3a1 1 0 0 1 1 1v9a1 1 0 0 1-1 1H4a1 1 0 0 1-1-1V9a1 1 0 0 1 1-1z"/><circle cx="12" cy="13" r="3.2" fill="#0058F3"/>'];
U.tiles=(host,o)=>{const {x,y,cols,rows,size,gap=10,rise=34}=o,ts=[];
 for(let r=0;r<rows;r++)for(let c=0;c<cols;c++){const i=r*cols+c,ic=U.TILE_ICONS[(i*3+r)%U.TILE_ICONS.length];
  host.insertAdjacentHTML('beforeend',`<div class="tile" style="left:${x+c*(size+gap)}px;top:${y+r*(size+gap)+(c%2?rise:0)}px;width:${size}px;height:${size}px;border-radius:${size*.2}px"><svg width="${size*.5}" height="${size*.5}" viewBox="0 0 24 24" fill="#fff">${ic}</svg></div>`);
  ts.push({el:host.lastElementChild,d:c+r*.6});}
 return ts;};
// each tile pops in on a diagonal; all fade at outAt
U.tilesAnim=(ts,t,a,step,outAt)=>{const ko=E(P(t,outAt,outAt+.4));ts.forEach(o=>{const s=a+o.d*step,p=P(t,s,s+.45),k=t<s?0:EB(p);o.el.style.opacity=t<s?0:Math.min(1,p*4)*(1-ko);o.el.style.transform=`scale(${Math.max(0,k)})`;});};

// ===== text animation from the glass reference: "flash-blue word flow" =====
// Words arrive one by one left to right (about 0.25 s apart). Each new word is saturated blue and settles to the final colour
// (navy on white, white on dark) over 0.3 s while it fades in. The line stays centred, so earlier words shift slightly left.
// After the hold the words leave RIGHT TO LEFT, each fading to a pale tone, then the next sentence starts.
// Sharp the whole time: no blur.
U.wordFlow=(host,text)=>{host.innerHTML=text.split(' ').map(w=>`<span class="wf" style="display:inline-block;white-space:pre;opacity:0">${w}</span>`).join(' ');return [...host.querySelectorAll('.wf')];};
U.wordFlowAnim=(ws,t,a,step,outAt,outStep=.09,final=[3,23,63],flash=[0,88,243],pale=[190,205,230])=>{
 const mix=(A,B,k)=>`rgb(${A.map((v,i)=>Math.round(v+(B[i]-v)*k)).join(',')})`;
 ws.forEach((w,i)=>{const s=a+i*step,k=E(P(t,s,s+.3)),o=E(P(t,outAt+(ws.length-1-i)*outStep,outAt+(ws.length-1-i)*outStep+.25));
  w.style.opacity=Math.min(1,k*2.5)*(1-o);w.style.color=o>0?mix(final,pale,o):mix(flash,final,k);w.style.transform=`translateX(${-o*8}px)`;});};

// ===== web calendar (owner's view): week grid with events, free slots and a booking that appears =====
// rows: 9:00 to 18:00, 44 px per hour, header 40 px. Returns html; ids: calEv<n>, calFree<n>, calNew
U.calendarHTML=()=>{const days=['Mon','Tue','Wed','Thu','Fri'],ev=[[0,10,11.5,'Cut'],[0,14,15,'Colour'],[1,9,10,'Consultation'],[1,12,13.5,'Cut'],[2,11,12,'Colour'],[3,9.5,10.5,'Cut'],[3,15,16.5,'Styling'],[4,9,10.5,'Colour'],[4,12,13,'Cut']];
 const top=h=>40+(h-9)*44;let g='';
 for(let h=9;h<=18;h++)g+=`<div style="position:absolute;left:0;right:0;top:${top(h)}px;height:1px;background:#e8edf5"></div><div style="position:absolute;left:8px;top:${top(h)-8}px;font-size:11px;color:#8a97ad;font-weight:600">${h}:00</div>`;
 days.forEach((d,i)=>{g+=`<div style="position:absolute;left:${64+i*171}px;top:0;width:171px;height:40px;text-align:center;line-height:40px;font-size:13px;font-weight:700;color:${i==4?'#0058F3':'#4a5b76'}">${d}${i==4?'<span style="margin-left:6px;background:#0058F3;color:#fff;border-radius:50%;padding:2px 6px;font-size:12px">5</span>':''}</div><div style="position:absolute;left:${64+i*171}px;top:0;width:1px;height:444px;background:#eef2f8"></div>`;});
 ev.forEach((e,i)=>{g+=`<div id="calEv${i}" style="position:absolute;left:${68+e[0]*171}px;width:163px;top:${top(e[1])+2}px;height:${(e[2]-e[1])*44-4}px;border-radius:8px;background:#e8eef9;border-left:4px solid #9fb4d9;padding:4px 8px;font-size:12px;font-weight:600;color:#4a5b76">${e[3]}</div>`;});
 [[15,'a'],[16.5,'b'],[17.5,'c']].forEach(([h,k],i)=>{g+=`<div id="calFree${i}" style="position:absolute;left:${68+4*171}px;width:163px;top:${top(h)+2}px;height:40px;border-radius:8px;border:2px dashed #0058F3;background:rgba(0,88,243,.06);opacity:0"></div>`;});
 g+=`<div id="calNew" style="position:absolute;left:${68+4*171}px;width:163px;top:${top(16.5)+2}px;height:62px;border-radius:8px;background:#0058F3;border-left:4px solid #003fb3;padding:6px 8px;font-size:12px;font-weight:700;color:#fff;opacity:0;box-shadow:0 8px 18px rgba(0,88,243,.4)">Cut<div style="font-weight:500;opacity:.85;margin-top:3px">16:30</div></div>`;
 return `<div style="position:absolute;inset:0;background:#fff;color:#03173F;font-family:'Inter',sans-serif">${g}</div>`;};
