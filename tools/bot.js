// A player for tests: looks ahead, dodges, answers. acc = chance of a right answer.
window.bot=(secs,acc=1,opt={})=>{const g=WD.game,F=1/60;let n=0;const O=o=>g.od(o),L=2.6;const cost=(l,h)=>{let c=0;const v=Math.max(g.v,10);for(const o of g.tr.o){if(o.gone||o.lane!==l)continue;const d=O(o)-g.pd;if(d+o.len<-1||d>v*1.5)continue;if(o.k==='T'){if(g.y>2.3)continue;const ramp=g.tr.o.some(r=>r.k==='R'&&r.lane===l&&Math.abs(r.d+6-o.d)<13&&r.d+r.len+13>o.d&&r.d-g.pd>-6&&(l!==g.lane||1)&&r.d<o.d);if(ramp&&d>0)continue;const vv=o.dy?1.4:1;c+=300/Math.max(1,d/vv)+20}else if(o.k==='R'){if(d<0&&l!==g.lane)c+=60;continue}else if(o.k==='B')c+=200/Math.max(1,d);else c+=4/Math.max(1,d)+(d<3?6:0)}return c};
 let think=0;for(;n<secs*60;n++){if(g.state==='dead'||g.state==='home')break;if(g.state==='win'&&g.asked)break;
 if(g.hint){g.act(g.hint.k==='side'?'left':g.hint.k)}
 if(g.state==='run'){const q=g.quizNow(),near=g.tr.o.some(o=>!o.gone&&Math.abs(O(o)-g.pd)<14&&O(o)+o.len>g.pd-.5);
  if(q&&q.on&&!q.over&&!near){const s=q.sets[q.i];if(s.pick===undefined)s.pick=Math.random()<acc?s.ok:(s.ok+1)%3;const t=s.pick-1;if(think--<=0&&t!==g.lane){g.act(t<g.lane?'left':'right');think=12}}
  else if(opt.path){let w=g.lane;for(const[e,s,n]of g.tr.path){if(g.pd<e){w=s;break}w=n}if(w!==g.lane&&think--<=0){g.act(w<g.lane?'left':'right');think=6}}
  else if(think--<=0&&Math.abs(g.x-g.lane*L)<.3){const c=[-1,0,1].map(l=>cost(l)+(Math.abs(l-g.lane)>1?1e3:0)+(l!==g.lane?.6:0));const cur=c[g.lane+1];let b=g.lane;for(const l of[-1,0,1])if(Math.abs(l-g.lane)<=1&&c[l+1]<c[b+1]-.5)b=l;
    if(b===g.lane&&c[g.lane+1]>12&&g.lane!==0){const far=c[2-(g.lane+1)];const o=-g.lane;if(cost(o)<c[g.lane+1]*.5&&cost(0)<c[g.lane+1])b=0}
    if(b!==g.lane){g.act(b<g.lane?'left':'right');think=9}}
  for(const o of g.tr.o){if(o.gone||o.lane!==g.lane)continue;const d=O(o)-g.pd;if(o.k==='L'&&d>0&&d<g.v*.2&&!g.air)g.act('up');if(o.k==='H'&&d>0&&d<g.v*.22&&g.roll<=.2&&g.y<2)g.act('down')}}
 g.update(F);opt.each&&opt.each(g)}return{t:+(n/60).toFixed(1),st:g.state,d:g.pd-g.d0|0,v:+g.v.toFixed(1),coins:g.coins,ok:g.ok,done:g.done,total:g.total,left:g.queue.length,score:g.score|0,lane:g.lane,word:g.word.got.join('')}};
