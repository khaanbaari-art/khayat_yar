from pathlib import Path
import re
a=Path("app/src/main/assets/tailoryaar")
h=(a/"index.html").read_text(encoding="utf-8")
j=(a/"app.js").read_text(encoding="utf-8")
c=(a/"style.css").read_text(encoding="utf-8")
old=re.search(r'<div class="settings-detail" id="settingsTheme" hidden>.*?</section>',h,re.S)
if not old: raise SystemExit("settingsTheme section not found")
ui='''<div class="settings-detail" id="settingsTheme" hidden>
<div class="settings-detail-head"><button class="soft" data-settings-home>→ بازگشت به تنظیمات</button><h2>🎨 رنگ و تم برنامه</h2><p class="muted">هر تم، ظاهر تمام صفحه‌ها را هماهنگ تغییر می‌دهد.</p></div>
<div class="panel"><h3>انتخاب رنگ اصلی</h3><div class="theme-palette">
<button class="theme-choice" data-theme-choice="blue"><i style="--swatch:#2467c7"></i><b>آبی کلاسیک</b></button>
<button class="theme-choice" data-theme-choice="turquoise"><i style="--swatch:#008f88"></i><b>آبی فیروزه‌ای</b></button>
<button class="theme-choice" data-theme-choice="purple"><i style="--swatch:#7950bd"></i><b>بنفش مدرن</b></button>
<button class="theme-choice" data-theme-choice="navy"><i style="--swatch:#263e68"></i><b>سرمه‌ای</b></button>
<button class="theme-choice" data-theme-choice="jade"><i style="--swatch:#287b50"></i><b>سبز یشمی</b></button>
<button class="theme-choice" data-theme-choice="burgundy"><i style="--swatch:#a52e50"></i><b>زرشکی</b></button>
<button class="theme-choice" data-theme-choice="gray"><i style="--swatch:#65717d"></i><b>خاکستری روشن</b></button>
<button class="theme-choice" data-theme-choice="blackgold"><i style="--swatch:#d4b15f"></i><b>مشکی و طلایی</b></button></div>
<div class="appearance-mode"><label for="displayMode">حالت نمایش</label><select id="displayMode"><option value="light">روشن</option><option value="dark">تاریک</option></select></div>
<p class="hint">رنگ انتخاب‌شده در نوار بالا، دکمه‌ها، کارت‌ها، منوها و تمام صفحه‌های داخلی اعمال می‌شود.</p></div></div>
<div class="settings-detail" id="settingsAppearance" hidden>
<div class="settings-detail-head"><button class="soft" data-settings-home>→ بازگشت به تنظیمات</button><h2>آیکون و چیدمان</h2><p class="muted">این انتخاب‌ها مستقل از رنگ تم هستند.</p></div><div class="panel">
<h3>سبک نمادها</h3><div class="choice-grid">
<button class="choice-card" data-icon-style="classic"><span class="choice-symbol">💳　👥　⚙️</span><b>کلاسیک</b><small>نمادهای اصلی و آشنا</small></button>
<button class="choice-card" data-icon-style="cash"><span class="choice-symbol">💸　🧑‍🤝‍🧑　🔧</span><b>پولی و مدرن</b><small>نمادهای مالی و امروزی</small></button>
<button class="choice-card" data-icon-style="colorful"><span class="choice-symbol">💰　🪡　🛠️</span><b>رنگی</b><small>نمادهای رنگی و متنوع</small></button>
<button class="choice-card" data-icon-style="outline"><span class="choice-symbol">▱　♧　⚙</span><b>خطی</b><small>نمادهای ظریف و ساده</small></button>
<button class="choice-card" data-icon-style="filled"><span class="choice-symbol">▰　⬤　◆</span><b>توپر</b><small>نمادهای پر و برجسته</small></button>
<button class="choice-card" data-icon-style="minimal"><span class="choice-symbol">◇　＋　⌂</span><b>مینیمال</b><small>نمادهای خلوت و کم‌جزئیات</small></button></div>
<h3 class="choice-heading">چیدمان صفحات</h3><div class="choice-grid">
<button class="choice-card" data-layout-style="comfortable"><span class="layout-preview"><i></i><i></i><i></i></span><b>استاندارد</b><small>فاصله‌های متعادل</small></button>
<button class="choice-card" data-layout-style="compact"><span class="layout-preview compact-preview"><i></i><i></i><i></i><i></i></span><b>فشرده</b><small>نمایش موارد بیشتر</small></button>
<button class="choice-card" data-layout-style="spacious"><span class="layout-preview spacious-preview"><i></i><i></i></span><b>باز و بزرگ</b><small>کارت‌ها و فاصله‌های بزرگ‌تر</small></button></div>
<p class="hint">تغییر چیدمان، اطلاعات مشتریان و سفارش‌ها را تغییر نمی‌دهد.</p></div></div></section>'''
h=h[:old.start()]+ui+h[old.end():]
needle='<button class="settings-folder" data-settings-open="theme"><span class="folder-icon">🎨</span><span><b>رنگ و تم برنامه</b><small>تغییر ظاهر برنامه</small></span><span class="folder-arrow">‹</span></button>'
if needle not in h: raise SystemExit("theme folder not found")
h=h.replace(needle,needle+'\n<button class="settings-folder" data-settings-open="appearance"><span class="folder-icon">▦</span><span><b>آیکون و چیدمان</b><small>انتخاب مستقل نمادها و نحوه نمایش</small></span><span class="folder-arrow">‹</span></button>',1)
(a/"index.html").write_text(h,encoding="utf-8")
j=j.replace("theme:'light'};","theme:'blue',displayMode:'light',iconStyle:'classic',layoutStyle:'comfortable'};",1)
j=j.replace("theme:raw.theme|| (raw.dark?'dark':'light')","theme:({'light':'blue','green':'jade','rose':'burgundy','dark':'blue'}[raw.theme]||raw.theme||'blue'),displayMode:raw.displayMode||((raw.dark||raw.theme==='dark')?'dark':'light'),iconStyle:raw.iconStyle||'classic',layoutStyle:raw.layoutStyle||'comfortable'",1)
j=re.sub(r"function jalaliDate\(value\)\{.*?function timeNow\(", "function jalaliDate(value){if(!value)return '—';const d=new Date(value+'T12:00:00');return new Intl.DateTimeFormat('fa-AF-u-ca-persian',{day:'numeric',month:'long',year:'numeric'}).format(d)}\nfunction timeNow(",j,count=1,flags=re.S)
m=re.search(r"\$\('themeBtn'\)\.onclick=.*?function updateDate\(\)",j,re.S)
if not m: raise SystemExit("old theme/date functions not found")
j=j[:m.start()]+"""$('themeBtn').onclick=()=>{db.displayMode=db.displayMode==='dark'?'light':'dark';applyTheme();saveLocal();loadSettings();toast(db.displayMode==='dark'?'حالت تاریک':'حالت روشن')};
function applyTheme(){const t=['blue','turquoise','purple','navy','jade','burgundy','gray','blackgold'];document.body.classList.remove(...t.map(x=>'theme-'+x),'dark','icons-classic','icons-outline','icons-rounded','icons-minimal','layout-comfortable','layout-compact','layout-spacious');document.body.classList.add('theme-'+(t.includes(db.theme)?db.theme:'blue'));if(db.displayMode==='dark')document.body.classList.add('dark');document.body.classList.add('icons-'+(db.iconStyle||'classic'),'layout-'+(db.layoutStyle||'comfortable'));db.dark=db.displayMode==='dark'}
function updateDate(){const d=new Date();const p=new Intl.DateTimeFormat('fa-AF-u-ca-persian',{day:'numeric',month:'long',year:'numeric'}).format(d);const w=new Intl.DateTimeFormat('fa-AF',{weekday:'long'}).format(d);$('todayDate').textContent=p+' · '+w}
"""+j[m.end():]
j=j.replace("theme:'settingsTheme'};","theme:'settingsTheme',appearance:'settingsAppearance'};")
j=j.replace("function loadSettings(){$('themeSelect').value=db.theme||'light';$('shopNameInput').value=db.profile.name;$('shopPhoneInput').value=db.profile.phone;$('shopAddressInput').value=db.profile.address;renderManagers()}","function loadSettings(){$('displayMode').value=db.displayMode||'light';$('shopNameInput').value=db.profile.name;$('shopPhoneInput').value=db.profile.phone;$('shopAddressInput').value=db.profile.address;document.querySelectorAll('[data-theme-choice]').forEach(b=>b.classList.toggle('selected',b.dataset.themeChoice===db.theme));document.querySelectorAll('[data-icon-style]').forEach(b=>b.classList.toggle('selected',b.dataset.iconStyle===(db.iconStyle||'classic')));document.querySelectorAll('[data-layout-style]').forEach(b=>b.classList.toggle('selected',b.dataset.layoutStyle===(db.layoutStyle||'comfortable')));renderManagers()}")
j=j.replace("$('saveTheme').onclick=()=>{db.theme=$('themeSelect').value;applyTheme();saveLocal();toast('تم ذخیره شد')};","""document.querySelectorAll('[data-theme-choice]').forEach(b=>b.addEventListener('click',()=>{db.theme=b.dataset.themeChoice;applyTheme();saveLocal();loadSettings();toast('تم رنگی تغییر کرد')}));
$('displayMode').onchange=e=>{db.displayMode=e.target.value;applyTheme();saveLocal();toast('حالت نمایش تغییر کرد')};
document.querySelectorAll('[data-icon-style]').forEach(b=>b.addEventListener('click',()=>{db.iconStyle=b.dataset.iconStyle;applyTheme();saveLocal();loadSettings();toast('سبک نمادها تغییر کرد')}));
document.querySelectorAll('[data-layout-style]').forEach(b=>b.addEventListener('click',()=>{db.layoutStyle=b.dataset.layoutStyle;applyTheme();saveLocal();loadSettings();toast('چیدمان تغییر کرد')}));""")
# Replace the actual icon glyphs in app icon slots throughout the UI.
j += r"""
(function(){
const maps={
 classic:{},
 cash:{'💳':'💸','👥':'🧑‍🤝‍🧑','🧵':'🪡','⚙️':'🔧','🖨️':'📠','💰':'💵','✓':'☑️','📅':'🗓️','🗑️':'❌','🔍':'🔎','📊':'📈','🏠':'🏡','📋':'🧾','📦':'📦','✂️':'🧷','➕':'💲','📞':'☎️'},
 colorful:{'💳':'💰','👥':'👨‍👩‍👧‍👦','🧵':'🪡','⚙️':'🛠️','🖨️':'🖨️','💰':'💎','✓':'🌟','📅':'🌈','🗑️':'🧹','🔍':'🔭','📊':'📈','🏠':'🏡','📋':'📒','📦':'🎁','✂️':'✂️','➕':'⭐','📞':'📱'},
 outline:{'💳':'▱','👥':'♧','🧵':'◉','⚙️':'⚙','🖨️':'▤','💰':'◇','✓':'✓','📅':'▦','🗑️':'⌫','🔍':'⌕','📊':'▥','🏠':'⌂','📋':'▤','📦':'□','✂️':'✂','➕':'＋','📞':'☎'},
 filled:{'💳':'▰','👥':'⬤⬤','🧵':'●','⚙️':'⚙','🖨️':'▣','💰':'◆','✓':'✔','📅':'▦','🗑️':'■','🔍':'●','📊':'▥','🏠':'⌂','📋':'▰','📦':'■','✂️':'✂','➕':'✚','📞':'☎'},
 minimal:{'💳':'◇','👥':'♙','🧵':'○','⚙️':'·','🖨️':'▤','💰':'＄','✓':'✓','📅':'□','🗑️':'×','🔍':'⌕','📊':'⋯','🏠':'⌂','📋':'≡','📦':'□','✂️':'/','➕':'+','📞':'·'}
};
const keys=['💳','👥','🧵','⚙️','🖨️','💰','✓','📅','🗑️','🔍','📊','🏠','📋','📦','✂️','➕','📞'];
const re=new RegExp(keys.join('|'),'gu');
const slots='.folder-icon,.quick>span,.stat>span,.icon-slot,[data-app-icon],nav button .nav-icon,.action-icon';
function render(){
 const style=(db&&db.iconStyle)||'classic', map=maps[style]||maps.classic;
 document.querySelectorAll(slots).forEach(el=>{
  if(el.closest('.topbar'))return;
  if(!el.dataset.kyIconOriginal)el.dataset.kyIconOriginal=el.textContent;
  el.textContent=el.dataset.kyIconOriginal.replace(re,g=>map[g]||g);
 });
}
document.addEventListener('click',e=>{const b=e.target.closest('[data-icon-style]');if(b)setTimeout(render,0)});
const mo=new MutationObserver(()=>{if(!window.__kyIconTick){window.__kyIconTick=true;requestAnimationFrame(()=>{window.__kyIconTick=false;render()})}});
if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',()=>{render();mo.observe(document.body,{childList:true,subtree:true})},{once:true});
else {render();mo.observe(document.body,{childList:true,subtree:true})}
})();
"""
(a/"app.js").write_text(j,encoding="utf-8")
c+="""
/* Complete themes and independent icon/layout controls */
:root{--accent:#2467c7;--accent-soft:#e4efff;--top-start:#174a91;--top-end:#367bd0}
.theme-blue{--bg:#edf4ff;--surface:#fff;--ink:#183455;--muted:#71849d;--line:#dce7f5;--accent:#2467c7;--accent-soft:#e4efff;--navy:#194d91;--gold:#2467c7;--gold2:#e4efff;--top-start:#174a91;--top-end:#367bd0}
.theme-turquoise{--bg:#eaf8f6;--surface:#fff;--ink:#16423f;--muted:#6c8986;--line:#d4ece8;--accent:#008f88;--accent-soft:#d9f2ee;--navy:#08756f;--gold:#008f88;--gold2:#d9f2ee;--top-start:#006c68;--top-end:#12a59a}
.theme-purple{--bg:#f4effc;--surface:#fff;--ink:#38284f;--muted:#827393;--line:#e8def5;--accent:#7950bd;--accent-soft:#eee5fb;--navy:#59378f;--gold:#7950bd;--gold2:#eee5fb;--top-start:#54328d;--top-end:#8960c5}
.theme-navy{--bg:#edf0f7;--surface:#fff;--ink:#202f4d;--muted:#748097;--line:#dce2ed;--accent:#263e68;--accent-soft:#e0e7f3;--navy:#263e68;--gold:#526d9e;--gold2:#e0e7f3;--top-start:#1b2d4f;--top-end:#405982}
.theme-jade{--bg:#edf7f0;--surface:#fff;--ink:#1d3e2c;--muted:#718879;--line:#dcebe0;--accent:#287b50;--accent-soft:#dff1e5;--navy:#205d3e;--gold:#287b50;--gold2:#dff1e5;--top-start:#205d3e;--top-end:#399263}
.theme-burgundy{--bg:#fbf0f2;--surface:#fff;--ink:#492632;--muted:#927681;--line:#efdee3;--accent:#a52e50;--accent-soft:#f7e1e8;--navy:#76243d;--gold:#a52e50;--gold2:#f7e1e8;--top-start:#76243d;--top-end:#b94b6b}
.theme-gray{--bg:#f1f3f5;--surface:#fff;--ink:#303a44;--muted:#7b8791;--line:#e0e5e9;--accent:#65717d;--accent-soft:#e8ecef;--navy:#46535f;--gold:#65717d;--gold2:#e8ecef;--top-start:#46535f;--top-end:#7a8792}
.theme-blackgold{--bg:#171717;--surface:#242424;--ink:#f3ead5;--muted:#b6aa91;--line:#484033;--accent:#d4b15f;--accent-soft:#3b3323;--navy:#c39b48;--gold:#d4b15f;--gold2:#3b3323;--top-start:#101010;--top-end:#393020;--shadow:0 12px 35px #0005}
.theme-blackgold .primary{color:#171717}.theme-blackgold input,.theme-blackgold select,.theme-blackgold textarea{background:#191919;color:var(--ink)}
body[class*="theme-"] .topbar,body[class*="theme-"] .welcome{background:linear-gradient(115deg,var(--top-start),var(--top-end))}
body[class*="theme-"] nav button:hover,body[class*="theme-"] nav button.active{background:var(--accent-soft);color:var(--accent)}
body[class*="theme-"] .primary{background:var(--accent)}body[class*="theme-"] .soft,body[class*="theme-"] .mini{background:var(--accent-soft);color:var(--accent)}
.theme-palette,.choice-grid{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:10px}
.theme-choice,.choice-card{display:flex;align-items:center;gap:10px;min-height:66px;padding:11px;border:1px solid var(--line);border-radius:14px;background:var(--surface);color:var(--ink);font:inherit;text-align:right;cursor:pointer}
.theme-choice i{display:block;width:32px;height:32px;flex:0 0 32px;border-radius:11px;background:var(--swatch);box-shadow:inset 0 0 0 2px #ffffff55}
.theme-choice b,.choice-card b{font-size:12px}.theme-choice.selected,.choice-card.selected{border:2px solid var(--accent);background:var(--accent-soft);padding:10px}
.appearance-mode{display:flex;align-items:center;gap:14px;margin-top:17px}.appearance-mode label{margin:0;min-width:95px}.appearance-mode select{max-width:180px}
.choice-card{display:grid;justify-items:start;gap:5px}.choice-card small{font-size:10px;color:var(--muted)}.choice-symbol{font-size:20px;letter-spacing:3px;min-height:28px}.choice-heading{margin-top:25px}
.layout-preview{height:34px;width:100%;display:flex;gap:5px;align-items:center}.layout-preview i{display:block;height:26px;flex:1;border:2px solid var(--accent);border-radius:6px;background:var(--accent-soft)}.compact-preview{gap:3px}.compact-preview i{height:20px}.spacious-preview{gap:12px}.spacious-preview i{height:30px}
.icons-outline .folder-icon,.icons-outline .quick>span,.icons-outline .stat>span{border:1px solid var(--accent);background:transparent;color:var(--accent);border-radius:10px}
.icons-rounded .folder-icon,.icons-rounded .quick>span,.icons-rounded .stat>span{border-radius:50%;background:var(--accent-soft);color:var(--accent)}
.icons-minimal .folder-icon,.icons-minimal .quick>span,.icons-minimal .stat>span{background:transparent;box-shadow:none;color:var(--accent);border-radius:5px}
.icons-classic .folder-icon{background:var(--accent-soft);color:var(--accent)}
.icons-outline nav button.active,.icons-minimal nav button.active{border:1px solid var(--accent)}
.layout-compact main{padding-top:16px}.layout-compact .item-card,.layout-compact .panel,.layout-compact .quick,.layout-compact .stat{padding:11px;border-radius:11px}.layout-compact .stack{gap:7px}.layout-compact .quick-grid,.layout-compact .stats{gap:8px}
.layout-spacious main{padding-top:32px}.layout-spacious .item-card,.layout-spacious .panel,.layout-spacious .quick,.layout-spacious .stat{padding:23px;border-radius:21px}.layout-spacious .stack{gap:16px}.layout-spacious .quick-grid,.layout-spacious .stats{gap:16px}
.dark{--bg:#0d1420;--surface:#172233;--ink:#edf1f6;--muted:#9ca8b8;--line:#29364a;--accent:#8db8f2;--accent-soft:#26384f;--navy:#244b7a;--gold:#8db8f2;--gold2:#26384f;--shadow:0 12px 35px #0005}.dark input,.dark select,.dark textarea{background:#111b2a;color:var(--ink)}
@media(max-width:700px){.theme-choice{min-height:58px;padding:8px}.theme-choice.selected{padding:7px}.theme-choice i{width:27px;height:27px;flex-basis:27px}.choice-card{min-height:94px}.layout-spacious .item-card,.layout-spacious .panel,.layout-spacious .quick,.layout-spacious .stat{padding:17px}}
"""
(a/"style.css").write_text(c,encoding="utf-8")
print("Applied 8 themes, separate icon/layout controls, and Afghan Solar Hijri date.")
