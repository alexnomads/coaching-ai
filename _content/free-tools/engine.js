(function(){
"use strict";
var T=window.TOOL,L=T.langs,$=function(s,r){return (r||document).querySelector(s)};
var root=$('#app'),res=$('#result'),state={};
function esc(s){return String(s==null?'':s).replace(/[&<>"']/g,function(c){return {'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]})}
function fill(s,o){return s.replace(/\{(\w+)\}/g,function(m,k){return o[k]==null?m:o[k]})}
function lines(s){return String(s||'').split('\n').map(function(x){return x.trim()}).filter(Boolean)}
var q=(location.search.match(/[?&]lang=(en|es|it)\b/)||[])[1],nav=(navigator.language||'en').slice(0,2),lang=q||(L[nav]?nav:'en'),shown=false;
function used(){try{(window.dataLayer=window.dataLayer||[]).push({event:'tool_used',tool:T.id,lang:lang})}catch(e){}}
function copyBtn(id,label,cls){return '<button type="button" class="btn '+(cls||'lime')+'" data-copy="'+id+'">'+esc(label)+'</button>'}
document.addEventListener('click',function(e){
  var b=e.target.closest('[data-copy]');if(b){var el=document.getElementById(b.getAttribute('data-copy')),t=el.value||el.textContent,old=b.textContent;
    var ok=function(){b.textContent=L[lang].ui.copied;setTimeout(function(){b.textContent=old},1800)};
    var bad=function(){var r=document.createRange();el.hidden=false;r.selectNodeContents(el);var s=getSelection();s.removeAllRanges();s.addRange(r);try{if(document.execCommand('copy'))ok()}catch(x){}};
    if(navigator.clipboard&&navigator.clipboard.writeText)navigator.clipboard.writeText(t).then(ok,bad);else bad();return}
  if(e.target.closest('[data-print]'))print();
  var g=e.target.closest('[data-lang]');if(g){save();lang=g.getAttribute('data-lang');try{history.replaceState(null,'',location.pathname+'?lang='+lang)}catch(x){}draw()}
});
function save(){root.querySelectorAll('input,textarea').forEach(function(i){if(i.type==='radio'){if(i.checked)state[i.name]=i.value}else if(i.value!==(i.defaultValue||''))state[i.name]=i.value})}
function field(f){var v=state[f.id]!=null?state[f.id]:(f.val||'');
  return '<label class="f">'+esc(f.l)+(f.h?'<small>'+esc(f.h)+'</small>':'')+(f.area?'<textarea name="'+f.id+'">'+esc(v)+'</textarea>':'<input name="'+f.id+'" type="'+(f.num?'number':'text')+'"'+(f.num?' inputmode="decimal" min="0" max="'+f.num+'" step="any"':'')+' value="'+esc(v)+'">')+'</label>'}
function draw(){
  var c=L[lang],u=c.ui;document.documentElement.lang=lang;
  document.querySelectorAll('[data-t]').forEach(function(n){var k=n.getAttribute('data-t');if(c[k]!=null)n.textContent=c[k];else if(u[k]!=null)n.textContent=u[k]});
  document.querySelectorAll('[data-href]').forEach(function(n){n.href=c.href[n.getAttribute('data-href')]});
  document.querySelectorAll('[data-lang]').forEach(function(n){n.setAttribute('aria-pressed',n.getAttribute('data-lang')===lang)});
  if(T.type==='score')root.innerHTML=c.q.map(function(x,i){return '<fieldset><legend><span class="area">'+esc(c.areas[x[0]])+'</span>'+esc(x[1])+'</legend>'+[0,1,2].map(function(n){var id='q'+i;return '<label class="opt"><input type="radio" name="'+id+'" value="'+n+'"'+(state[id]===String(n)?' checked':'')+'><span>'+esc(x[2][n])+'</span></label>'}).join('')+'</fieldset>'}).join('')+'<p class="miss" id="miss" role="alert" hidden></p><button class="btn" type="submit">'+esc(c.go)+'</button>';
  else root.innerHTML=(T.type==='roi'?'<div class="two">':'')+c.fields.map(field).join('')+(T.type==='roi'?'</div>':'<button class="btn" type="submit">'+esc(c.go)+'</button>');
  if(T.type==='roi')run();else if(shown)run();else res.innerHTML='';
}
function val(id){var n=root.elements[id];return n?n.value.trim():''}
function num(id,mx){var n=parseFloat(val(id));return isFinite(n)&&n>0?Math.min(n,mx):0}
function run(){return {score:score,roi:roi,brief:brief,proposal:proposal}[T.type]()}
function score(){
  var c=L[lang],u=c.ui,sum={},max={},low=[],open=0,tot=0;
  c.q.forEach(function(x,i){var r=root.querySelector('input[name=q'+i+']:checked');if(!r){open++;return}var v=+r.value;sum[x[0]]=(sum[x[0]]||0)+v;max[x[0]]=(max[x[0]]||0)+2;tot+=v;if(v<2)low.push([v,i,x])});
  var m=$('#miss');if(open){m.hidden=false;m.textContent=fill(u.missing,{n:open});return false}m.hidden=true;
  var pct=Math.round(tot/(c.q.length*2)*100),band=c.bands[pct<40?0:pct<75?1:2];low.sort(function(a,b){return a[0]-b[0]||a[1]-b[1]});low=low.slice(0,3);
  var facts=c.areas.map(function(a,i){return '- '+a+': '+Math.round(sum[i]/max[i]*100)+'/100'}).join('\n'),weak=low.map(function(z){return '- '+z[2][1]+' '+z[2][2][z[0]]}).join('\n')||'- '+u.none;
  res.innerHTML='<div class="out"><p class="big">'+pct+'<span style="font-size:.4em">/100</span></p><h2>'+esc(band[0])+'</h2><p>'+esc(band[1])+'</p>'+c.areas.map(function(a,i){var p=Math.round(sum[i]/max[i]*100);return '<div class="bar"><span>'+esc(a)+'</span><i><b style="width:'+p+'%"></b></i><span>'+p+'</span></div>'}).join('')+
   (low.length?'<h3 style="margin-top:24px">'+esc(c.first)+'</h3><ol class="todo">'+low.map(function(z){return '<li>'+esc(z[2][3])+'</li>'}).join('')+'</ol>':'')+'<div class="row">'+copyBtn('pr',c.copy)+'</div><p class="note">'+esc(c.note)+'</p></div><div class="card"><h3>'+esc(u.prompt)+'</h3><pre id="pr"></pre></div>';
  $('#pr').textContent=fill(c.prompt,{score:pct,areas:facts,weak:weak});return true}
function roi(){
  var c=L[lang],loc={en:'en-GB',es:'es-ES',it:'it-IT'}[lang],cur=new Intl.NumberFormat(loc,{style:'currency',currency:'EUR',maximumFractionDigits:0}),nf=new Intl.NumberFormat(loc,{maximumFractionDigits:1});
  var h=num('hours',2000),r=num('rate',1000),s=num('share',100)/100,t=num('tools',100000),k=num('setup',1000000),wk=48;
  function calc(sh){var gross=h*sh*r*wk,net=gross-t*12;return {back:h*sh,gross:gross,net:net,first:net-k,pay:net>0?k/(net/12):null}}
  var a=calc(s),half=calc(s/2),pay=a.pay==null?c.never:a.pay<.1?c.now:fill(c.months,{n:nf.format(a.pay)});
  function kv(x,y){return '<div class="kv"><span>'+esc(x)+'</span><b>'+esc(y)+'</b></div>'}
  res.innerHTML='<div class="out"><p class="big">'+esc(cur.format(a.first))+'</p><h2>'+esc(a.first>=0?c.pos:c.neg)+'</h2>'+kv(c.r_back,nf.format(a.back)+' h')+kv(c.r_gross,cur.format(a.gross))+kv(c.r_net,cur.format(a.net))+kv(c.r_pay,pay)+kv(c.r_half,cur.format(half.first))+'<div class="row">'+copyBtn('pr',c.copy)+'</div><p class="note">'+esc(c.note)+'</p></div><div class="card"><h3>'+esc(c.ui.prompt)+'</h3><pre id="pr"></pre></div>';
  $('#pr').textContent=fill(c.prompt,{hours:nf.format(h),rate:nf.format(r),share:nf.format(s*100),tools:nf.format(t),setup:nf.format(k),first:cur.format(a.first),pay:pay,half:cur.format(half.first)});return true}
function brief(){
  var c=L[lang],o={},d=c.ph;['me','market','rivals','care'].forEach(function(k){o[k]=val(k)||d[k]});
  o.rivals=lines(o.rivals).slice(0,15).map(function(x){return '- '+x}).join('\n');o.care=lines(o.care).map(function(x){return '- '+x}).join('\n');
  res.innerHTML='<div class="card"><h2>'+esc(c.ready)+'</h2><p>'+esc(c.how)+'</p><div class="row">'+copyBtn('pr',c.copy)+'</div><pre id="pr"></pre></div>';$('#pr').textContent=fill(c.prompt,o);return true}
function proposal(){
  var c=L[lang],p=c.p,o={};c.fields.forEach(function(f){o[f.id]=val(f.id)||('['+f.l+']')});
  var steps=lines(o.steps),d=new Date(),loc={en:'en-GB',es:'es-ES',it:'it-IT'}[lang],date=d.toLocaleDateString(loc,{day:'numeric',month:'long',year:'numeric'});
  var secs=[[p.problem,o.problem],[p.goal,o.goal],[p.steps,steps],[p.time,o.time],[p.price,o.price],[p.not,o.not],[p.next,o.next]];
  var head=fill(p.title,{client:o.client}),by=fill(p.by,{me:o.me,date:date});
  res.innerHTML='<div class="doc"><h2>'+esc(head)+'</h2><p>'+esc(by)+'</p>'+secs.map(function(s){return '<h3>'+esc(s[0])+'</h3>'+(Array.isArray(s[1])?'<ol>'+s[1].map(function(x){return '<li>'+esc(x)+'</li>'}).join('')+'</ol>':'<p>'+esc(s[1]).replace(/\n/g,'<br>')+'</p>')}).join('')+'</div><div class="card noprint"><h2>'+esc(c.check)+'</h2><ul>'+c.checks.map(function(x){return '<li>'+esc(x)+'</li>'}).join('')+'</ul><div class="row">'+copyBtn('pr',c.copy)+'<button type="button" class="btn line" data-print>'+esc(c.print)+'</button></div><pre id="pr" hidden></pre></div>';
  $('#pr').textContent='# '+head+'\n\n'+by+'\n\n'+secs.map(function(s){return '## '+s[0]+'\n\n'+(Array.isArray(s[1])?s[1].map(function(x,i){return (i+1)+'. '+x}).join('\n'):s[1])}).join('\n\n')+'\n';return true}
root.addEventListener('submit',function(e){e.preventDefault();save();if(run()){shown=true;used();res.scrollIntoView({behavior:matchMedia('(prefers-reduced-motion:reduce)').matches?'auto':'smooth'})}});
var once=false;root.addEventListener('input',function(){if(T.type==='roi'){save();run();if(!once){once=true;used()}}});
draw();
})();
