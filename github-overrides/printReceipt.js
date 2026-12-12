window.printReceipt=(id,type)=>{
 const o=db.orders.find(x=>x.id===id);if(!o)return toast('سفارش پیدا نشد');
 const liveCustomer=db.customers.find(x=>x.id===o.customerId)||{};
 const c={...liveCustomer,...(o.snapshot?.customer||{})};
 const p={...(db.profile||{}),...(o.snapshot?.shop||{})};
 const tailor=type==='tailor';
 const pick=(obj,keys)=>{for(const k of keys){const v=obj?.[k];if(v!==undefined&&v!==null&&String(v).trim()!=='')return v;}return '';};
 const logo=pick(p,['logo','logoUrl','shopLogo','image','photo']);
 const shopName=pick(p,['name','shopName','title','businessName'])||'خیاطی';
 const shopAddress=pick(p,['address','shopAddress','location','shopLocation']);
 const shopPhone=pick(p,['phone','shopPhone','mobile','contact','phoneNumber']);
 const clean=obj=>Object.entries(obj||{}).filter(([k,v])=>v!==undefined&&v!==null&&String(v).trim()!=='');
 const modelNames={sleeve:'مدل آستین',collar:'مدل یقه',pocket:'مدل جیب',skirt:'مدل دامن',shirt:'مدل پیراهن',pants:'مدل پتلون',vest:'مدل واسکت',coat:'مدل کرتی',front:'مدل پیش',back:'مدل پشت'};
 const customerName=pick(c,['name','customerName','fullName'])||pick(o,['customerName'])||'—';
 const customerPhone=pick(c,['phone','mobile','phoneNumber','contact'])||pick(o,['customerPhone'])||'—';
 const customerLabel=/^محترم\s/.test(String(customerName))?customerName:'محترم '+customerName;
 const models=clean(c.models||c.modelDetails||o.models);
 const measurements=clean(c.measurements||c.sizes||c.measurement);
 const modelLines=models.map(([k,v])=>(modelNames[k]||k)+': '+v).join('\n')||'ثبت نشده';
 const measurementLines=measurements.map(([k,v])=>k+': '+v).join('\n')||'ثبت نشده';
 const delivery=pick(o,['delivery','deliveryDate','dueDate','pickupDate']);
 const deliveryDate=delivery?(typeof jalaliDate==='function'?jalaliDate(delivery):String(delivery)):'ثبت نشده';
 const total=pick(o,['price','total','totalPrice']);
 const advance=pick(o,['advance','paid','prepayment']);
 const balance=pick(o,['balance','remaining','due']);
 const details=[
  'جزئیات سفارش',
  'شماره سفارش: '+(pick(o,['no','orderNo','number'])||'—'),
  'توضیحات: '+(pick(o,['notes','description'])||pick(c,['notes','description'])||'—'),
  'تاریخ تحویل: '+deliveryDate
 ];
 let lines;
 if(tailor){
  lines=['نام مشتری: '+customerName,'تماس مشتری: '+customerPhone,'مدل‌های لباس',modelLines,'اندازه‌ها',measurementLines,'تاریخ تحویل: '+deliveryDate];
 }else{
  lines=[shopName,customerLabel,...details,
   'مبلغ کل: '+(total!==''?fmt(total):'—')+' افغانی',
   'پیش‌پرداخت: '+(advance!==''?fmt(advance):'—')+' افغانی',
   'باقی‌مانده: '+(balance!==''?fmt(balance):'—')+' افغانی',
   'آدرس خیاط: '+(shopAddress||'ثبت نشده'),
   'شماره تماس خیاط: '+(shopPhone||'ثبت نشده')];
 }
 const htmlEscape=s=>String(s??'').replace(/[&<>"']/g,ch=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[ch]));
 if(window.AndroidTailor&&AndroidTailor.printReceipt){
  const render=()=>{
   const canvas=document.createElement('canvas'),ctx=canvas.getContext('2d'),width=384,pad=16,lineHeight=28;
   ctx.font='22px Tahoma, Arial, sans-serif';
   const wrapped=[];
   lines.forEach(line=>{
    const words=String(line).split(/\s+/);let current='';
    words.forEach(word=>{const next=current?current+' '+word:word;if(ctx.measureText(next).width>width-pad*2&&current){wrapped.push(current);current=word;}else current=next;});
    wrapped.push(current);
   });
   const hasLogo=!!(!tailor&&logo);
   let top=hasLogo?150:20;
   const height=top+wrapped.length*lineHeight+24;
   canvas.width=width;canvas.height=height;
   ctx.fillStyle='#fff';ctx.fillRect(0,0,width,height);
   ctx.fillStyle='#000';ctx.font='22px Tahoma, Arial, sans-serif';ctx.textAlign='right';ctx.textBaseline='top';ctx.direction='rtl';
   let y=top;
   wrapped.forEach((line,i)=>{
    if(!tailor&&i===0){ctx.font='bold 23px Tahoma, Arial, sans-serif';}
    else if(!tailor&&line==='جزئیات سفارش'){ctx.font='bold 22px Tahoma, Arial, sans-serif';}
    else ctx.font='21px Tahoma, Arial, sans-serif';
    ctx.fillText(line,width-pad,y);y+=lineHeight;
   });
   const send=()=>{try{const imageData=canvas.toDataURL('image/png');if(!imageData||imageData.length<100){toast('تصویر رسید ساخته نشد');return;}AndroidTailor.printReceipt(imageData,'');}catch(e){toast('خطا در آماده‌سازی چاپ فارسی: '+(e&&e.message?e.message:''));}};
   if(hasLogo){const img=new Image();img.onload=()=>{const maxW=150,maxH=120,scale=Math.min(maxW/img.width,maxH/img.height,1),w=img.width*scale,h=img.height*scale;ctx.drawImage(img,(width-w)/2,12,w,h);send();};img.onerror=send;img.src=logo;}
   else send();
  };
  render();return;
 }
 const body=tailor
  ? '<p><b>نام مشتری:</b> '+htmlEscape(customerName)+'</p><p><b>تماس مشتری:</b> '+htmlEscape(customerPhone)+'</p><h3>مدل‌های لباس</h3>'+models.map(([k,v])=>'<p>'+htmlEscape(modelNames[k]||k)+': '+htmlEscape(v)+'</p>').join('')+'<h3>اندازه‌ها</h3>'+measurements.map(([k,v])=>'<p>'+htmlEscape(k)+': '+htmlEscape(v)+'</p>').join('')+'<p><b>تاریخ تحویل:</b> '+htmlEscape(deliveryDate)+'</p>'
  : (!tailor&&logo?'<div style="text-align:center"><img src="'+htmlEscape(logo)+'" style="max-width:110px;max-height:110px;object-fit:contain"></div>':'')+'<h3>'+htmlEscape(customerLabel)+'</h3>'+lines.slice(2).map(x=>'<p>'+htmlEscape(x)+'</p>').join('');
 const w=window.open('','_blank');if(!w)return toast('اجازه بازکردن پنجره چاپ داده نشد');
 w.document.write('<!doctype html><html dir="rtl"><meta charset="utf-8"><title>چاپ سفارش</title><style>body{font-family:Tahoma,Arial;width:280px;margin:12px auto;font-size:13px;line-height:1.8}h3{text-align:center}p{margin:5px 0}@media print{body{width:auto;margin:0}}</style><body>'+body+'<script>window.onload=()=>window.print()<\\/script></body></html>');w.document.close();
};