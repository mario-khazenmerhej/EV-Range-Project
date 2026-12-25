"""EV range dashboard. Run with python -m streamlit run app.py."""
import streamlit as st
import physics as ph

st.set_page_config(page_title="EV Range Project", page_icon="⚡", layout="wide")
st.html("""<style>.stMainBlockContainer{padding:4rem 3% 2rem;max-width:1520px}</style>""")

# Precompute the fixed parts of the Python model. The browser interpolates
# between samples during motion so dragging never waits on a Python rerun.
model = {
    "air": [ph.calculate_air_density(t) for t in range(-20, 51)],
    "roll": [ph.calculate_rolling_resistance(1, 1, i / 2) for i in range(-30, 31)],
    "slope": [ph.calculate_slope_force(1, i / 2) for i in range(-30, 31)],
    "drag": [ph.calculate_drag(1, 1, 1, v) for v in range(251)],
    "velocity": [ph.calculate_mechanical_power(1, v) for v in range(251)],
    "charge": [ph.calculate_energy(1, p) for p in range(101)],
}

HTML = """
<div id="ev">
<header><div><h1>EV Range Project</h1><span>Compare driving range at different speeds and road conditions.</span></div><button id="reset">Reset settings</button></header>
<div class="grid">
<aside>
<h3>Vehicle</h3>
<div class="pair">
<label>Capacity (kWh)<input type="number" id="capacity" min="1" step="1" value="75"></label>
<label>Mass (kg)<input type="number" id="mass" min="1" step="1" value="1800"></label>
</div>
<div id="charge"></div>
<h3>Driving conditions</h3><div id="drive"></div>
<label class="ac">Air conditioning<input type="checkbox" id="ac"></label>
<div id="intensity" hidden><select aria-label="AC intensity"><option>Low</option><option selected>Medium</option><option>High</option></select></div>
<details><summary>Advanced settings</summary><div id="advanced"></div></details>
</aside>
<main>
<div class="metrics">
<div>Available energy<b id="energy"></b></div><div>Battery power<b id="power"></b></div>
<div>kWh / 100 km<b id="cons"></b></div><div>Estimated range<b id="range"></b></div>
</div>
<section class="hero">
<div class="read"><small>● Current speed</small><b id="now"></b><span id="nowRange"></span></div>
<div class="scene">
<div class="track"><div class="road"></div><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 260 90" >
          <defs><linearGradient id="evpaint" x2="0" y2="1">
            <stop stop-color="#fff"/><stop offset=".55" stop-color="#b7deeb"/>
            <stop offset="1" stop-color="#477088"/></linearGradient></defs>
          <ellipse cx="131" cy="80" rx="110" ry="5" fill="#071522"/>
          <path fill="url(#evpaint)" d="M16 60L20 43 56 37Q96 9 137 19Q154 21 188 42L222 48Q241 52 244 66L240 74 20 74Z"/>
          <path fill="#142d40" d="M65 40Q88 22 112 22L114 40ZM118 22Q145 20 179 42L121 40Z"/>
          <path fill="#36566a" d="M84 37L103 25 110 25 111 37ZM125 25L145 38 132 38Z"/>
          <path fill="#ff775e" d="M19 47L48 48 40 53 18 52Z"/>
          <path fill="#efffff" d="M211 51L231 54 238 60 221 58Z"/>
          <path stroke="#527182" fill="none" d="M73 66L179 66M117 43L116 65M127 48h9M84 47h9"/>
          <path stroke="#96ffe0" stroke-width="2" d="M80 71H176"/>
          <g fill="#0c1926" stroke="#598298" stroke-width="2">
            <circle cx="56" cy="69" r="18"/><circle cx="203" cy="69" r="18"/></g>
          <g fill="none" stroke="#d1e9f3" stroke-width="3" stroke-dasharray="13 6">
            <circle class="rim" cx="56" cy="69" r="12"/><circle class="rim" cx="203" cy="69" r="12"/></g>
        </svg></div>
</div>
<div class="read best"><small>◆ Most efficient</small><b id="peak"></b><span id="peakRange"></span></div>
<div class="status"><span id="weather"></span><span id="compare"></span><span id="grade"></span></div>
</section>
<section class="plot">
<div class="title"><h2>Range by speed</h2><button id="motion">Pause animation</button></div>
<canvas aria-label="Estimated range in kilometers by speed in kilometers per hour"></canvas>
<div class="legend"><span><i></i>Current speed <b id="red"></b></span><span><i></i>Most efficient <b id="green"></b></span></div>
</section>
<footer>Constant speed, no wind. The model compares speeds from 1 to 250 km/h. Temperature affects air density. AC loads are estimates.</footer>
</main></div></div>
"""

CSS = """
*{box-sizing:border-box}
#ev{font:14px/1.45 system-ui,sans-serif;color:#c1cfe1;background:#0c1422;padding:24px;border-radius:21px;font-variant-numeric:tabular-nums;color-scheme:dark}
header,.title,.ac,.row,.status,.legend,.legend span{display:flex;justify-content:space-between;align-items:center;gap:8px}
header{margin-bottom:24px;color:#9caec5}
h1,h2,h3{margin:0;color:#f6faff;font-weight:620;letter-spacing:-.03em}
h1{font-size:28px}h2{font-size:18px}h3{font-size:16px;margin-bottom:14px}
.grid{display:grid;grid-template-columns:minmax(256px,24%) minmax(0,1fr);gap:20px}
aside,.plot,.hero,.metrics{background:#121f31;border:1px solid #26374d;border-radius:16px}
aside{padding:20px;align-self:start}
main{min-width:0}aside h3:not(:first-child),details{border-top:1px solid #2b3a50;margin-top:22px;padding-top:18px}
.pair,.metrics{display:grid;grid-template-columns:1fr 1fr;gap:12px;font-size:13px}
input,select,button{font:inherit;color:#eff6ff}
input[type=number],select,button{background:#0d1828;border:1px solid #34455b;border-radius:8px;padding:9px}
input[type=number],select{display:block;width:100%;min-width:0;margin-top:6px;font-size:16px}
button,summary{cursor:pointer}button{font-size:12px;padding:7px 12px}button:hover{background:#253953}
.row{margin:17px 0 6px}output{font-weight:600;color:#e3f4ff}
input[type=range]{appearance:none;width:100%;height:24px;cursor:pointer;background:transparent;margin:0;display:block;touch-action:pan-y}
input[type=range]::-webkit-slider-runnable-track{background:linear-gradient(to right,var(--tone,#68cafc) var(--pct),#34455b var(--pct));height:5px;border-radius:6px}
input[type=range]::-webkit-slider-thumb{appearance:none;width:16px;height:16px;background:white;border-radius:100%;margin-top:-5.5px;box-shadow:0 0 0 4px #80cfff28;transition:box-shadow .2s}
input[type=range]:active::-webkit-slider-thumb{box-shadow:0 0 0 7px #80cfff46}
.ac{margin-top:19px}input[type=checkbox]{appearance:none;background:#42546b;width:40px;height:22px;border-radius:20px;cursor:pointer}
input[type=checkbox]:checked{background:#118c79}input[type=checkbox]:before{content:'';display:block;background:white;border-radius:100%;height:16px;width:16px;margin:3px;transition:transform .2s}
input[type=checkbox]:checked:before{transform:translateX(18px)}
.metrics{grid-template-columns:repeat(4,1fr);padding:16px 20px;color:#acbdd3}
.metrics b,.read b{display:block;font-size:clamp(18px,1.65vw,26px);color:white;white-space:nowrap;letter-spacing:-.03em}
em{font-size:13px;font-weight:500;font-style:normal;letter-spacing:0}
.hero{position:relative;isolation:isolate;margin:15px 0;display:grid;grid-template-columns:1fr 1.55fr 1fr;align-items:center;padding:0 3%;overflow:hidden;background:radial-gradient(ellipse at 50% 55%,var(--sky),#101f32 75%)}
.read{z-index:1}.read b{font-size:clamp(23px,2.5vw,38px)}.read small{font-size:11px;text-transform:uppercase;letter-spacing:.06em;color:#ff8186;font-weight:700}
.best{text-align:right}.best small{color:#68f3ba}
.scene{height:152px;position:relative;mask-image:linear-gradient(90deg,transparent,#000 12%,#000 88%,transparent)}
.track{position:absolute;width:100%;top:66%;will-change:transform}
.track svg{position:absolute;width:min(68%,218px);bottom:-2px;left:50%;transform:translateX(-50%)}
.rim{transform-origin:center;transform-box:fill-box}
.road{position:absolute;width:170%;left:-20%;border-top:2px solid #c2e0ff99;height:11px;background:repeating-linear-gradient(90deg,#e2eeff88 0 26px,transparent 26px 60px) 0 6px/100% 2px no-repeat}
.status{grid-column:1/-1;border-top:1px solid #ffffff24;font-size:13px;padding:10px 0;text-align:center}
#weather{font-weight:700}#compare{color:#e1f8f4}
.plot{padding:14px 18px}canvas{width:100%;height:clamp(245px,32vh,370px);display:block;touch-action:pan-y}
.legend{justify-content:center;gap:24px;flex-wrap:wrap;font-size:13px}.legend b{color:white}
i{width:10px;height:10px;background:#ff606b;border-radius:100%}.legend span+span i{background:#48e8aa;border-radius:1px;transform:rotate(45deg)}
footer{font-size:12px;color:#a2b4cc;margin-top:12px}
@media(max-width:1000px){.grid{grid-template-columns:238px minmax(0,1fr);gap:12px}aside,#ev{padding:12px}.metrics{grid-template-columns:1fr 1fr}.scene{height:128px}.legend{gap:10px}.read small{letter-spacing:0}}
@media(max-width:780px){.grid{display:block}aside{margin-bottom:12px}.hero{grid-template-columns:1fr 1fr;padding-top:12px}.scene{grid-row:2;grid-column:1/-1;height:132px}.status{font-size:11px}.plot{padding:10px}.legend{font-size:12px}header span{display:none}h1{font-size:22px}.track svg{width:min(55%,180px)}}
"""
JS = r"""
export default function(component) {
 const root = component.parentElement, model = component.data;
 const $ = selector => root.querySelector(selector);
 const get = id => $('#'+id);
 const write = (id, text) => {if(get(id).innerHTML !== text) get(id).innerHTML=text};
 const canvas = $('canvas'), ctx = canvas.getContext('2d');
 const reduced = matchMedia('(prefers-reduced-motion: reduce)').matches;
 let paused=reduced, last=0, frame, phase=0, pointer=null, dirty=true;
 const target={}, state={}, controls=[];
 const clamp=(v,a,b)=>Math.max(a,Math.min(b,v));
 const lerp=(a,b,t)=>a+(b-a)*t;
 function sample(array,index){
   index=clamp(index,0,array.length-1);
   return lerp(array[Math.floor(index)],array[Math.ceil(index)],index%1);
 }
 function slider(group,id,name,min,max,step,value,unit,digits=0){
   const label=document.createElement('label');
   label.innerHTML='<div class="row">'+name+'<output></output></div><input type="range">';
   const input=label.querySelector('input');
   Object.assign(input,{min,max,step,defaultValue:String(value),value:String(value)});
   input.setAttribute('aria-label',name);
   get(group).append(label);
   function update(){
     const v=Number(input.value);
     target[id]=v;
     label.querySelector('output').textContent=Number(v.toFixed(digits))+unit;
     input.style.setProperty('--pct',100*(v-min)/(max-min)+'%');
     if(id==='temp')input.style.setProperty('--tone',color(v,1));
     dirty=true;
   }
   input.oninput=update;
   controls.push(()=>{input.value=value;update()});
   update();
 }
 // The same temperature scale drives the sky, thermometer and slider.
 function color(t,a){
   const stops=[[-20,31,100,255],[5,51,179,255],[20,104,214,210],[32,255,155,48],[50,255,55,45]];
   const j=clamp(stops.findIndex(s=>s[0]>=t),1,4), l=stops[j-1],r=stops[j];
   const rgb=[1,2,3].map(i=>Math.round(lerp(l[i],r[i],(t-l[0])/(r[0]-l[0]))));
   return 'rgba('+rgb.join(',')+','+a+')';
 }
 slider('charge','pct','Battery charge',0,100,1,80,'%');
 slider('drive','speed','Speed',1,250,1,100,' km/h');
 slider('drive','temp','Outside temperature',-20,50,1,20,' °C');
 slider('drive','angle','Road inclination',-15,15,0.5,0,'°',1);
 slider('advanced','cd','Drag coefficient',0.1,1,0.01,0.23,'',2);
 slider('advanced','area','Frontal area',1,6,0.1,2.3,' m²',1);
 slider('advanced','rr','Rolling coefficient',0.001,0.05,0.001,0.01,'',3);
 slider('advanced','eff','Drivetrain efficiency',60,100,1,90,'%');
 slider('advanced','regen','Regenerative efficiency',0,100,1,70,'%');
 for(const id of ['mass','capacity']){
   const field=get(id);
   field.oninput=()=>{if(field.validity.valid && field.value && Number.isSafeInteger(+field.value)){target[id]=+field.value;dirty=true}};
   field.onchange=field.onblur=()=>{field.value=String(Math.max(1,Math.round(+field.value||target[id])));field.oninput();field.value=target[id]};
   controls.push(()=>{field.value=field.defaultValue;field.oninput()});
   field.oninput();
 }
 function climate(){
   get('intensity').hidden=!get('ac').checked;
   target.aux=500+(get('ac').checked?[750,1500,2500][$('select').selectedIndex]:0);
   dirty=true;
 }
 get('ac').onchange=$('select').onchange=climate;
 climate();
 get('reset').onclick=()=>{controls.forEach(reset=>reset());get('ac').checked=false;$('select').selectedIndex=1;climate()};
 function motion(){get('motion').textContent=paused?'Resume animation':'Pause animation';dirty=true}
 get('motion').onclick=()=>{paused=!paused;motion()};
 motion();
 Object.assign(state,target);

 // Evaluate the Python force coefficients for each speed, in SI units.
 function simulate(s){
   const energy=s.capacity*sample(model.charge,s.pct);
   const k=sample(model.air,s.temp+20)*s.cd*s.area;
   const index=30+2*s.angle;
   const road=s.mass*(s.rr*sample(model.roll,index)+sample(model.slope,index));
   function point(v){
     const wheels=(road+k*sample(model.drag,v))*sample(model.velocity,v);
     const power=((wheels>=0?wheels*100/s.eff:wheels*s.regen/100)+s.aux)/1000;
     return {v,power,cons:100*power/v,km:power>0?energy*v/power:null};
   }
   const line=Array.from({length:250},(_,i)=>point(i+1));
   const finite=line.filter(p=>p.km!==null);
   const high=finite.reduce((a,p)=>p.km>a.km?p:a,{km:-1});
   return {energy,line,now:point(s.speed),best:energy>0&&finite.length===250?high:null,high};
 }
 const fmt=v=>v.toLocaleString('en-US',{minimumFractionDigits:1,maximumFractionDigits:1});
 const speedText=v=>Math.round(v)+' <em>km/h</em>';
 const distance=p=>p.km===null?'No net discharge':fmt(p.km)+' km';
 function display(s,{energy,now,best}){
   write('energy',energy.toFixed(2)+' <em>kWh</em>');
   write('power',now.power.toFixed(2)+' <em>kW</em>');
   write('cons',now.cons.toFixed(2));
   write('range',now.km===null?'—':fmt(now.km)+' <em>km</em>');
   write('now',speedText(s.speed));write('nowRange',distance(now));
   write('peak',best?speedText(best.v):'—');write('peakRange',best?distance(best):'Unavailable');
   write('red',Math.round(s.speed)+' km/h');write('green',best?best.v+' km/h':'—');
   write('compare',!energy?'Battery empty':!best?'No finite peak on this descent':best.v===Math.round(s.speed)?'At peak range':fmt(Math.max(0,best.km-now.km))+' km more at '+best.v+' km/h');
   write('grade',(s.angle>0?'+':'')+Number(s.angle.toFixed(1))+'° slope');
   write('weather',Math.round(s.temp)+' °C');
   get('weather').style.color=color(s.temp,1);
   $('.hero').style.setProperty('--sky',color(s.temp,.40));
   $('.track').style.transform='rotate('+(-s.angle)+'deg)';
 }
 let W,H,scale=0;
 function resize(){
   const dpr=window.devicePixelRatio||1;
   W=canvas.clientWidth; H=canvas.clientHeight;
   canvas.width=Math.round(W*dpr);canvas.height=Math.round(H*dpr);
   ctx.setTransform(dpr,0,0,dpr,0,0);dirty=true;
 }
 const observer=new ResizeObserver(resize);observer.observe(canvas);resize();
 canvas.onpointermove=e=>{pointer=e.clientX-canvas.getBoundingClientRect().left;dirty=true};
 canvas.onpointerleave=()=>{pointer=null;dirty=true};
 function graph({line,now,best,energy},peak,selected){
   const left=52,right=W-19,top=34,bottom=H-34;
   const X=v=>left+(right-left)*(v-1)/249,Y=km=>bottom-(bottom-top)*km/scale;
   ctx.clearRect(0,0,W,H);
   const text=(str,x,y,c,align='center',bold=false)=>{
     ctx.fillStyle=c;ctx.textAlign=align;ctx.font=(bold?'600 ':'')+'12px system-ui';ctx.fillText(str,x,y);
   };
   if(!energy||!line.some(p=>p.km!==null)){
     text(!energy?'Increase battery charge to compare ranges':'No net discharge at these speeds',W/2,H/2,'#bdd6ec');return;
   }
   text('km',left,14,'#9cb6ce','left');
   for(let i=0;i<=4;i++){
     const n=scale*i/4,y=Y(n);
     ctx.fillStyle='#27394c';ctx.fillRect(left,y,right-left,1);
     text(n>9999?n.toExponential(0):Number(n.toPrecision(3)).toString(),left-8,y+4,'#a5bad1','right');
   }
   for(const v of (W<460?[1,100,200,250]:[1,50,100,150,200,250]))text(v,X(v),bottom+16,'#a5bad1');
   text('Speed (km/h)',(left+right)/2,H-1,'#bbcede');
   const gradient=ctx.createLinearGradient(0,top,0,bottom);
   gradient.addColorStop(0,'#59bdff40');gradient.addColorStop(1,'#59bdff02');
   ctx.save();ctx.beginPath();ctx.rect(left,top-1,right-left,bottom-top+2);ctx.clip();
   let first=null,prev=null;
   function finish(){
     if(!prev)return;
     ctx.strokeStyle='#73c8ff';ctx.lineWidth=2.6;ctx.lineJoin='round';ctx.stroke();
     ctx.lineTo(X(prev.v),bottom);ctx.lineTo(X(first.v),bottom);ctx.closePath();ctx.fillStyle=gradient;ctx.fill();
     first=prev=null;
   }
   for(const p of line){
     if(p.km===null){finish();continue}
     if(!first){first=p;ctx.beginPath();ctx.moveTo(X(p.v),Y(p.km))}
     else ctx.lineTo(X(p.v),Y(p.km));
     prev=p;
   }
   finish();ctx.restore();
   const red='#ff606b',green='#48e8aa';
   function mark(p,diamond,below,hideLabel){
     if(!p||p.km===null)return;
     const x=X(p.v),y=Y(p.km),c=diamond?green:red;
     ctx.save();ctx.translate(x,y);ctx.beginPath();
     if(diamond){ctx.rotate(Math.PI/4);ctx.rect(-7,-7,14,14)}
     else ctx.arc(0,0,hideLabel?4:6,0,2*Math.PI);
     ctx.fillStyle=c;ctx.fill();ctx.lineWidth=1.6;ctx.strokeStyle='#111f31';ctx.stroke();ctx.restore();
     if(!hideLabel)text(Math.round(p.v)+' km/h',clamp(x,left+24,right-29),y+(below?23:-14),c,'center',true);
   }
   mark(peak,true,false,false);
   mark(selected,false,peak&&Math.abs(X(peak.v)-X(selected.v))<85&&Math.abs(Y(peak.km)-Y(selected.km))<40,peak&&Math.round(peak.v)===Math.round(selected.v));
   if(pointer!==null&&pointer>=left&&pointer<=right){
     let p=line[Math.round((pointer-left)*249/(right-left))];
     if(best&&Math.abs(pointer-X(best.v))<7)p=best;
     if(Math.abs(pointer-X(now.v))<7)p=now;
     const x=X(p.v),tx=clamp(x+12,left,right-142);
     ctx.fillStyle='#c5deff66';ctx.fillRect(x,top,1,bottom-top);
     ctx.fillStyle='#071321';ctx.fillRect(tx,top+6,142,53);
     text(Math.round(p.v)+' km/h',tx+9,top+26,'white','left',true);
     text(distance(p),tx+9,top+46,'#8dd7ff','left');
   }
 }
 // Follow the latest target rather than queuing an animation for every event.
 const track=$('.road'), wheels=root.querySelectorAll('.rim');
 let result,peak=null;
 function tick(time){
   const dt=Math.min(50,time-last||16);last=time;
   const t=paused?1:1-Math.exp(-dt/80);
   let moving=false;
   for(const key of Object.keys(target)){
     if(state[key]===target[key])continue;
     const next=lerp(state[key],target[key],t);
     state[key]=Math.abs(next-target[key])<0.00001?target[key]:next;
     moving=true;
   }
   if(moving||!result)result=simulate(state);
   if(moving||dirty){
     display(state,result);
     scale=Math.max(.00001,result.high.km*1.03);
     if(result.best){
       const v=peak?lerp(peak.v,result.best.v,t):result.best.v;
       const u=Math.abs(v-result.best.v)<.01?result.best.v:v;
       peak={v:u,km:lerp(result.line[Math.floor(u)-1].km,result.line[Math.ceil(u)-1].km,u%1)};
     }else peak=null;
     graph(result,peak,result.now);
     dirty=!!peak&&peak.v!==result.best.v;
   }
   if(!paused){
     phase=(phase+state.speed*dt/1000)%600000;
     track.style.transform='translateX('+(-phase%60)+'px)';
     for(const wheel of wheels)wheel.style.transform='rotate('+(phase*3.8)+'deg)';
   }
   frame=requestAnimationFrame(tick);
 }
 frame=requestAnimationFrame(tick);
 return ()=>{cancelAnimationFrame(frame);observer.disconnect()};
}
"""

dashboard = st.components.v2.component("ev_dashboard", html=HTML, css=CSS, js=JS)
dashboard(data=model, key="ev")
