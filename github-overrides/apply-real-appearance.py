from pathlib import Path

base = Path("app/src/main/assets/tailoryaar")
js_path = base / "app.js"
css_path = base / "style.css"

runtime = r"""
/* KhiyatYar real appearance controls: delegated events work across all app pages. */
(function(){
 const iconMaps={
  outline:{'👤':'♙','☀️':'☼','文':'文','☰':'☷','⚙️':'⚙','👥':'♧','✂️':'✂','🧵':'◉','💳':'▤','✓':'✓','📋':'▤','📦':'▣','💰':'◈','🖨️':'▤','📅':'▦','🔍':'⌕','➕':'＋','🗑️':'⌫','📞':'☎','🏠':'⌂','🔔':'♧','📊':'▥','🛒':'▱','💵':'＄','🧾':'▤','↩️':'↶','✏️':'✎'},
  filled:{'👤':'●','☀️':'☀','文':'文','☰':'☷','⚙️':'⚙','👥':'♟','✂️':'✂','🧵':'●','💳':'▰','✓':'✔','📋':'▰','📦':'▣','💰':'◆','🖨️':'▤','📅':'▦','🔍':'⌕','➕':'✚','🗑️':'▣','📞':'☎','🏠':'⌂','🔔':'◆','📊':'▥','🛒':'▰','💵':'＄','🧾':'▤','↩️':'↶','✏️':'✎'},
  rounded:{'👤':'⬤','☀️':'☼','文':'文','☰':'☷','⚙️':'⚙','👥':'⬤⬤','✂️':'✂','🧵':'◉','💳':'▰','✓':'✔','📋':'▤','📦':'▣','💰':'◆','🖨️':'▤','📅':'▦','🔍':'⌕','➕':'＋','🗑️':'▣','📞':'☎','🏠':'⌂','🔔':'◆','📊':'▥','🛒':'▱','💵':'＄','🧾':'▤','↩️':'↶','✏️':'✎'},
  minimal:{'👤':'♙','☀️':'☼','文':'文','☰':'≡','⚙️':'· · ·','👥':'♧','✂️':'✂','🧵':'○','💳':'▱','✓':'✓','📋':'▤','📦':'□','💰':'◇','🖨️':'▤','📅':'▦','🔍':'⌕','➕':'+','🗑️':'×','📞':'☎','🏠':'⌂','🔔':'·','📊':'▥','🛒':'▱','💵':'＄','🧾':'▤','↩️':'↶','✏️':'/'} 
 };
 const emojiRE=/👤|☀️|文|☰|⚙️|👥|✂️|🧵|💳|✓|📋|📦|💰|🖨️|📅|🔍|➕|🗑️|📞|🏠|🔔|📊|🛒|💵|🧾|↩️|✏️/gu;
 const iconTargets='button, nav a, nav button, .quick, .stat, .folder-icon, .icon, [class*="icon"], [aria-label], [title]';
 function refreshIcons(){
  const style=(window.__khiyatAppearance&&window.__khiyatAppearance.icon)||'classic';
  document.querySelectorAll(iconTargets).forEach(el=>{
   if(el.closest('.theme-palette,.choice-grid,.choice-symbol,.layout-preview')) return;
   if(!el.querySelectorAll) return;
   const nodes=[];const walker=document.createTreeWalker(el,NodeFilter.SHOW_TEXT);
   while(walker.nextNode()){const n=walker.currentNode;emojiRE.lastIndex=0;if(emojiRE.test(n.nodeValue)){emojiRE.lastIndex=0;nodes.push(n)}}
   nodes.forEach(n=>{
    if(!n.__kyOriginal)n.__kyOriginal=n.nodeValue;
    if(style==='classic'){n.nodeValue=n.__kyOriginal;return;}
    const map=iconMaps[style]||iconMaps.outline;
    n.nodeValue=n.__kyOriginal.replace(emojiRE,m=>map[m]||m);
   });
   el.classList.toggle('ky-icon-rounded',style==='rounded');
   el.classList.toggle('ky-icon-outline',style==='outline');
   el.classList.toggle('ky-icon-filled',style==='filled');
   el.classList.toggle('ky-icon-minimal',style==='minimal');
  });
 }
 function apply(){
  let icon='classic',layout='comfortable';
  try{
   if(typeof db!=='undefined'){
    icon=db.iconStyle||icon;layout=db.layoutStyle||layout;
   }
  }catch(e){}
  if(!['classic','outline','filled','rounded','minimal'].includes(icon))icon='classic';
  if(!['comfortable','compact','spacious'].includes(layout))layout='comfortable';
  window.__khiyatAppearance={icon,layout};
  document.body.classList.remove('ky-icons-classic','ky-icons-outline','ky-icons-filled','ky-icons-rounded','ky-icons-minimal','ky-layout-comfortable','ky-layout-compact','ky-layout-spacious');
  document.body.classList.add('ky-icons-'+icon,'ky-layout-'+layout);
  refreshIcons();
  document.querySelectorAll('[data-icon-style]').forEach(b=>b.classList.toggle('selected',b.dataset.iconStyle===icon));
  document.querySelectorAll('[data-layout-style]').forEach(b=>b.classList.toggle('selected',b.dataset.layoutStyle===layout));
 }
 document.addEventListener('click',function(e){
  const ib=e.target.closest('[data-icon-style]');
  const lb=e.target.closest('[data-layout-style]');
  if(!ib&&!lb)return;
  try{
   if(typeof db!=='undefined'){
    if(ib)db.iconStyle=ib.dataset.iconStyle;
    if(lb)db.layoutStyle=lb.dataset.layoutStyle;
    if(typeof saveLocal==='function')saveLocal();
   }
  }catch(err){}
  if(ib)window.__khiyatAppearance={...(window.__khiyatAppearance||{}),icon:ib.dataset.iconStyle};
  if(lb)window.__khiyatAppearance={...(window.__khiyatAppearance||{}),layout:lb.dataset.layoutStyle};
  apply();
 },true);
 const observer=new MutationObserver(()=>{if(!window.__kyIconRefreshQueued){window.__kyIconRefreshQueued=true;requestAnimationFrame(()=>{window.__kyIconRefreshQueued=false;refreshIcons()})}});
 function start(){apply();observer.observe(document.body,{childList:true,subtree:true});}
 if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',start,{once:true});else start();
 window.addEventListener('pageshow',apply);
})();
"""
js = js_path.read_text(encoding="utf-8")
if "KhiyatYar real appearance controls" not in js:
    js_path.write_text(js + "\n\n" + runtime + "\n", encoding="utf-8")

css = r"""
/* Real app-wide icon family and layout changes */
.ky-icons-outline button .folder-icon,.ky-icons-outline .quick>span,.ky-icons-outline .stat>span{background:transparent!important;border:1.7px solid currentColor!important;border-radius:9px!important}
.ky-icons-filled button .folder-icon,.ky-icons-filled .quick>span,.ky-icons-filled .stat>span{background:var(--accent-soft)!important;color:var(--accent)!important;border:0!important;font-weight:900}
.ky-icons-rounded button .folder-icon,.ky-icons-rounded .quick>span,.ky-icons-rounded .stat>span{border-radius:50%!important;background:var(--accent-soft)!important;color:var(--accent)!important}
.ky-icons-minimal button .folder-icon,.ky-icons-minimal .quick>span,.ky-icons-minimal .stat>span{background:transparent!important;border:0!important;box-shadow:none!important;color:var(--accent)!important}
.ky-icons-outline button,.ky-icons-filled button,.ky-icons-rounded button,.ky-icons-minimal button{transition:background .18s,border-color .18s,color .18s}
.ky-icons-outline .quick,.ky-icons-filled .quick,.ky-icons-rounded .quick,.ky-icons-minimal .quick{border:1px solid var(--line)}
.ky-layout-compact main{padding:12px!important}
.ky-layout-compact .quick-grid,.ky-layout-compact .stats,.ky-layout-compact .grid,.ky-layout-compact .cards-grid,.ky-layout-compact [class*="grid"]{gap:8px!important}
.ky-layout-compact .quick,.ky-layout-compact .stat,.ky-layout-compact .item-card,.ky-layout-compact .panel,.ky-layout-compact .customer-card,.ky-layout-compact .order-card,.ky-layout-compact [class*="card"]{padding:10px!important;border-radius:12px!important}
.ky-layout-compact h2,.ky-layout-compact .section-title{font-size:17px!important}
.ky-layout-compact .quick b,.ky-layout-compact .item-card h3{font-size:14px!important}
.ky-layout-compact .quick small,.ky-layout-compact .item-card small{font-size:11px!important}
.ky-layout-spacious main{padding:26px!important}
.ky-layout-spacious .quick-grid,.ky-layout-spacious .stats,.ky-layout-spacious .grid,.ky-layout-spacious .cards-grid,.ky-layout-spacious [class*="grid"]{gap:17px!important}
.ky-layout-spacious .quick,.ky-layout-spacious .stat,.ky-layout-spacious .item-card,.ky-layout-spacious .panel,.ky-layout-spacious .customer-card,.ky-layout-spacious .order-card,.ky-layout-spacious [class*="card"]{padding:22px!important;border-radius:21px!important}
.ky-layout-spacious h2,.ky-layout-spacious .section-title{font-size:21px!important}
.ky-layout-spacious .quick b,.ky-layout-spacious .item-card h3{font-size:17px!important}
.ky-layout-spacious .quick small,.ky-layout-spacious .item-card small{font-size:13px!important}
.ky-layout-comfortable main{padding:18px!important}
.ky-layout-comfortable .quick-grid,.ky-layout-comfortable .stats,.ky-layout-comfortable .grid,.ky-layout-comfortable .cards-grid{gap:12px!important}
.ky-layout-comfortable .quick,.ky-layout-comfortable .stat,.ky-layout-comfortable .item-card,.ky-layout-comfortable .panel,.ky-layout-comfortable .customer-card,.ky-layout-comfortable .order-card{padding:16px!important;border-radius:17px!important}
@media(max-width:700px){
 .ky-layout-compact main{padding:10px!important}
 .ky-layout-spacious main{padding:18px!important}
 .ky-layout-spacious .quick,.ky-layout-spacious .stat,.ky-layout-spacious .item-card,.ky-layout-spacious .panel{padding:16px!important}
}

/* Small readability polish for the approved top bar; preserve its overall layout and color */
.topbar{min-height:88px!important;padding-top:9px!important;padding-bottom:9px!important}
.topbar .brand,.topbar .brand-title,.topbar strong{font-size:clamp(17px,4.2vw,20px)!important;font-weight:850!important;line-height:1.55!important}
.topbar .top-date,#todayDate,.topbar time{font-size:clamp(11px,3vw,13px)!important;font-weight:750!important;line-height:1.8!important;letter-spacing:0!important}
.topbar button,.topbar .icon-btn{min-width:46px;min-height:46px;font-size:21px!important;transition:transform .18s ease,background .18s ease}
.topbar button:active,.topbar .icon-btn:active{transform:scale(.96)}
/* Gentle motion for the home dashboard's shortcut and statistic icons only */
.quick>span,.stat>span{display:inline-flex;align-items:center;justify-content:center;transform-origin:50% 70%;animation:ky-home-icon-float 3.4s ease-in-out infinite}
.quick:nth-child(2)>span,.stat:nth-child(2)>span{animation-delay:.35s}
.quick:nth-child(3)>span,.stat:nth-child(3)>span{animation-delay:.7s}
.quick:nth-child(4)>span,.stat:nth-child(4)>span{animation-delay:1.05s}
.quick:active>span,.stat:active>span{animation:ky-home-icon-tap .32s ease-out}
.quick,.stat{transition:transform .2s ease,box-shadow .2s ease}
.quick:active,.stat:active{transform:translateY(-2px)}
@keyframes ky-home-icon-float{0%,100%{transform:translateY(0) rotate(0)}50%{transform:translateY(-3px) rotate(-2deg)}}
@keyframes ky-home-icon-tap{0%{transform:scale(1)}45%{transform:scale(1.16) rotate(-7deg)}100%{transform:scale(1)}}
@media(prefers-reduced-motion:reduce){.quick>span,.stat>span{animation:none!important}.quick,.stat,.topbar button{transition:none!important}}

"""
oldcss=css_path.read_text(encoding="utf-8")
if "Real app-wide icon family and layout changes" not in oldcss:
    css_path.write_text(oldcss+"\n"+css+"\n",encoding="utf-8")
print("Added app-wide icon styles, independent layouts, readable header polish and subtle home icon motion.")
