window.printReceipt=(id,type)=>{
 const o=db.orders.find(x=>x.id===id);if(!o)return toast('سفارش پیدا نشد');
 const liveCustomer=db.customers.find(x=>x.id===o.customerId)||{};
 const c={...(o.snapshot?.customer||{}),...liveCustomer};
 const tailor=type==='tailor';
 const norm=k=>String(k||'').toLowerCase().replace(/[^a-z0-9\u0600-\u06ff]/g,'');
 const aliases={
  name:['shopname','businessname','storename','tailorname','نامخیاطی','نامفروشگاه','نام'],
  address:['shopaddress','businessaddress','storeaddress','address','آدرس','نشانی'],
  phone:['shopphone','businessphone','storephone','phone','mobile','contact','شمارهتماس','تلفن'],
  logo:['shoplogo','businesslogo','storelogo','logo','logourl','تصویرلوگو','لوگو'],
  slogan:['slogan','tagline','shopSlogan','businessSlogan','شعار','شعارخیاطی']
 };
 const roots=[db.profile,db.settings,db.shop,db.business,db.store,o.snapshot?.shop].filter(Boolean);
 const parseMaybe=v=>{if(typeof v!=='string')return v;const s=v.trim();if((s.startsWith('{')&&s.endsWith('}'))||(s.startsWith('[')&&s.endsWith(']'))){try{return JSON.parse(s)}catch(e){}}return v;};
 try{for(let i=0;i<localStorage.length;i++){const k=localStorage.key(i),v=parseMaybe(localStorage.getItem(k));if(/profile|setting|shop|business|store|logo|خیاط|پروفایل/i.test(k||''))roots.push(v);}}catch(e){}
 const find=(kind)=>{
  const keys=aliases[kind].map(norm);let found='';
  const walk=(obj,depth=0)=>{
   if(found||!obj||depth>5)return;
   if(Array.isArray(obj)){obj.forEach(v=>walk(v,depth+1));return;}
   if(typeof obj!=='object')return;
   for(const [k,v] of Object.entries(obj)){
    if(keys.includes(norm(k))&&v!==null&&v!==undefined&&String(v).trim()!==''){found=v;return;}
   }
   for(const v of Object.values(obj))if(v&&typeof v==='object')walk(v,depth+1);
  };
  roots.forEach(r=>walk(r));return found;
 };
 const logoValue=find('logo');
 const slogan=find('slogan')||'ظرافت در دوخت زیبایی در پوشش';
 const logo=typeof logoValue==='object'?(logoValue.dataUrl||logoValue.url||logoValue.src||''):logoValue;
 const shopName=String((db.profile&&db.profile.name)||find('name')||'خیاطی').trim()||'خیاطی';
 const shopAddress=find('address');
 const shopPhone=find('phone');
 const pick=(obj,keys)=>{for(const k of keys){const v=obj?.[k];if(v!==undefined&&v!==null&&String(v).trim()!=='')return v;}return '';};
 const clean=obj=>Object.entries(obj||{}).filter(([k,v])=>v!==undefined&&v!==null&&String(v).trim()!=='');
 const modelNames={sleeve:'مدل آستین',collar:'مدل یقه',pocket:'مدل جیب',skirt:'مدل دامن',shirt:'مدل پیراهن',pants:'مدل پتلون',vest:'مدل واسکت',coat:'مدل کرتی',front:'مدل پیش',back:'مدل پشت'};
 const customerName=pick(c,['name','customerName','fullName'])||pick(o,['customerName'])||'—';
 const customerPhone=pick(c,['phone','mobile','phoneNumber','contact'])||pick(o,['customerPhone'])||'—';
 const customerLabel=/^محترم\s/.test(String(customerName))?customerName:'محترم '+customerName;
 const models=clean(c.models||c.modelDetails||o.models);
 const measurements=clean(c.measurements||c.sizes||c.measurement);
 const delivery=pick(o,['delivery','deliveryDate','dueDate','pickupDate']);
 const deliveryDate=delivery?(typeof jalaliDate==='function'?jalaliDate(delivery):String(delivery)):'ثبت نشده';
 const total=pick(o,['price','total','totalPrice']);
 const advance=pick(o,['advance','paid','prepayment']);
 const balance=pick(o,['balance','remaining','due']);
 const details=['شماره سفارش: '+(pick(o,['no','orderNo','number'])||'—'),'توضیحات: '+(pick(o,['notes','description'])||pick(c,['notes','description'])||'—'),'تاریخ تحویل: '+deliveryDate];
 const measurementRows=measurements;
 const lines=tailor
  ? ['نام مشتری: '+customerName,'تماس مشتری: '+customerPhone,'مدل‌های لباس',...models.map(([k,v])=>(modelNames[k]||k)+': '+v),'اندازه‌ها','تاریخ تحویل: '+deliveryDate]
  : [customerLabel,...details,'مبلغ کل: '+(total!==''?fmt(total):'—')+' افغانی','پیش‌پرداخت: '+(advance!==''?fmt(advance):'—')+' افغانی','باقی‌مانده: '+(balance!==''?fmt(balance):'—')+' افغانی','آدرس خیاط: '+(shopAddress||'ثبت نشده'),'شماره تماس خیاط: '+(shopPhone||'ثبت نشده')];
 const htmlEscape=s=>String(s??'').replace(/[&<>"']/g,ch=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[ch]));
 if(window.AndroidTailor&&AndroidTailor.printReceipt){
  const render=()=>{
   const width=384,pad=22,lineHeight=36,canvas=document.createElement('canvas'),ctx=canvas.getContext('2d');
   ctx.font='25px Tahoma, Arial, sans-serif';
   const wrapped=[];
   lines.forEach(line=>{
    const words=String(line).split(/\s+/);let current='';
    words.forEach(word=>{const next=current?current+' '+word:word;if(ctx.measureText(next).width>width-pad*2&&current){wrapped.push(current);current=word;}else current=next;});
    wrapped.push(current);
   });
   const hasLogo=!!(!tailor&&logo),top=hasLogo?190:28;
   const separators=tailor?2:4;
   canvas.width=width;canvas.height=top+wrapped.length*lineHeight+(tailor?measurementRows.length*lineHeight:0)+(!tailor&&slogan?lineHeight+18:0)+separators*20+48;
   ctx.fillStyle='#fff';ctx.fillRect(0,0,width,canvas.height);
   ctx.fillStyle='#000';ctx.textAlign='right';ctx.textBaseline='top';ctx.direction='rtl';
   let y=top;
   wrapped.forEach((line,i)=>{
    const isCustomer=!tailor&&i===0;
    const isMoney=!tailor&&/مبلغ کل|پیش‌پرداخت|باقی‌مانده/.test(line);
    ctx.font=isCustomer?'bold 27px Tahoma, Arial, sans-serif':isMoney?'bold 25px Tahoma, Arial, sans-serif':'25px Tahoma, Arial, sans-serif';
    ctx.fillText(line,width-pad,y);y+=lineHeight;
    if(!tailor&&(/تاریخ تحویل|باقی‌مانده/.test(line))){ctx.fillRect(pad,y+3,width-pad*2,1);y+=15;}
   });
   if(tailor&&measurementRows.length){y+=2;ctx.font='25px Tahoma, Arial, sans-serif';measurementRows.forEach(([label,value])=>{ctx.textAlign='right';ctx.fillText(String(modelNames[label]||label)+':',width-pad,y);ctx.textAlign='left';ctx.fillText(String(value),pad,y);y+=lineHeight;});}
   if(!tailor&&slogan){y+=18;ctx.textAlign='center';ctx.font='italic 21px Tahoma, Arial, sans-serif';ctx.fillText(String(slogan),width/2,y);}
   const send=()=>{try{const imageData=canvas.toDataURL('image/png');if(!imageData||imageData.length<100){toast('تصویر رسید ساخته نشد');return;}AndroidTailor.printReceipt(imageData,'');}catch(e){toast('خطا در چاپ رسید: '+(e&&e.message?e.message:''));}};
   if(hasLogo){const img=new Image();img.onload=()=>{const maxW=180,maxH=138,scale=Math.min(maxW/img.width,maxH/img.height,1),w=img.width*scale,h=img.height*scale;ctx.drawImage(img,(width-w)/2,12,w,h);ctx.fillStyle='#000';ctx.textAlign='center';ctx.font='bold 25px Tahoma, Arial, sans-serif';ctx.fillText(shopName,width/2,top-27);send();};img.onerror=()=>{ctx.textAlign='center';ctx.font='bold 23px Tahoma, Arial, sans-serif';ctx.fillText(shopName,width/2,16);send();};img.src=logo;}
   else if(!tailor){ctx.textAlign='center';ctx.font='bold 23px Tahoma, Arial, sans-serif';ctx.fillText(shopName,width/2,12);send();}
   else send();
  };
  render();return;
 }
 const body=tailor
  ? '<h3>اطلاعات سفارش</h3><p><b>نام مشتری:</b> '+htmlEscape(customerName)+'</p><p><b>تماس مشتری:</b> '+htmlEscape(customerPhone)+'</p><h3>مدل‌های لباس</h3>'+models.map(([k,v])=>'<p>'+htmlEscape(modelNames[k]||k)+': '+htmlEscape(v)+'</p>').join('')+'<h3>اندازه‌ها</h3>'+measurements.map(([k,v])=>'<p>'+htmlEscape(k)+': '+htmlEscape(v)+'</p>').join('')+'<p><b>تاریخ تحویل:</b> '+htmlEscape(deliveryDate)+'</p>'
  : (logo?'<div style="text-align:center"><img src="'+htmlEscape(logo)+'" style="max-width:110px;max-height:90px;object-fit:contain"></div>':'')+'<h3>'+htmlEscape(shopName)+'</h3><h3>'+htmlEscape(customerLabel)+'</h3>'+lines.slice(1).map(x=>'<p>'+htmlEscape(x)+'</p>').join('');
 const w=window.open('','_blank');if(!w)return toast('اجازه بازکردن پنجره چاپ داده نشد');
 w.document.write('<!doctype html><html dir="rtl"><meta charset="utf-8"><title>چاپ سفارش</title><style>body{font-family:Tahoma,Arial;width:280px;margin:12px auto;font-size:15px;line-height:1.95}h3{text-align:center;font-size:17px;border-bottom:1px solid #888;padding-bottom:7px}p{margin:7px 0}@media print{body{width:auto;margin:0}}</style><body>'+body+'<script>window.onload=()=>window.print()<\\/script></body></html>');w.document.close();
};