window.printReceipt=(id,type)=>{
 const o=db.orders.find(x=>x.id===id);if(!o)return toast('سفارش پیدا نشد');
 const c=o.snapshot?.customer||db.customers.find(x=>x.id===o.customerId)||{measurements:{},models:{}};
 const p=o.snapshot?.shop||db.profile||{};
 const tailor=type==='tailor', logo=p.logo||'';
 const clean=obj=>Object.entries(obj||{}).filter(([k,v])=>String(v??'').trim()!=='');
 const modelNames={sleeve:'مدل آستین',collar:'مدل یقه',pocket:'مدل جیب',skirt:'مدل دامن'};
 const customerName=c.name||o.customerName||'—';
 const customerPhone=c.phone||o.customerPhone||'—';
 const customerLabel=String(customerName).startsWith('محترم')?customerName:'محترم '+customerName;
 const measurementLines=clean(c.measurements).map(([k,v])=>k+': '+v).join('\n')||'ثبت نشده';
 const modelLines=clean(c.models).map(([k,v])=>(modelNames[k]||k)+': '+v).join('\n')||'ثبت نشده';
 const deliveryDate=o.delivery?jalaliDate(o.delivery):'ثبت نشده';
 let plain;
 if(tailor){
  plain='نام مشتری: '+customerName+'\n'
   +'تماس مشتری: '+customerPhone+'\n'
   +'مدل‌های لباس\n'+modelLines+'\n'
   +'اندازه‌ها\n'+measurementLines+'\n'
   +'تاریخ تحویل: '+deliveryDate+'\n';
 }else{
  plain=(p.name||'خیاطی')+'\n'
   +customerLabel+'\n'
   +'جزئیات سفارش\n'
   +'شماره سفارش: '+(o.no||'—')+'\n'
   +'مدل‌های لباس\n'+modelLines+'\n'
   +'اندازه‌ها\n'+measurementLines+'\n'
   +'توضیحات: '+(o.notes||c.notes||'—')+'\n'
   +'مبلغ کل: '+fmt(o.price)+' افغانی\n'
   +'پیش‌پرداخت: '+fmt(o.advance)+' افغانی\n'
   +'باقی‌مانده: '+fmt(o.balance)+' افغانی\n'
   +'آدرس خیاط: '+(p.address||'')+'\n'
   +'شماره تماس خیاط: '+(p.phone||'')+'\n';
 }
 if(window.AndroidTailor){
  if(AndroidTailor.printReceipt){AndroidTailor.printReceipt(tailor?'':logo,plain);return;}
  if(AndroidTailor.printText){AndroidTailor.printText(plain);return;}
 }
 const body=tailor
  ? '<p><b>نام مشتری:</b> '+esc(customerName)+'</p><p><b>تماس مشتری:</b> '+esc(customerPhone)+'</p><h3>مدل‌های لباس</h3>'+clean(c.models).map(([k,v])=>'<p>'+esc(modelNames[k]||k)+': '+esc(v)+'</p>').join('')+'<h3>اندازه‌ها</h3>'+clean(c.measurements).map(([k,v])=>'<p>'+esc(k)+': '+esc(v)+'</p>').join('')+'<p><b>تاریخ تحویل:</b> '+esc(deliveryDate)+'</p>'
  : (logo?'<div style="text-align:center"><img src="'+logo+'" style="max-width:110px;max-height:110px;object-fit:contain"></div>':'')
   +'<h3 style="text-align:center">'+esc(customerLabel)+'</h3><hr><b>جزئیات سفارش</b><p>شماره سفارش: '+esc(o.no||'—')+'</p><h4>مدل‌های لباس</h4>'+clean(c.models).map(([k,v])=>'<p>'+esc(modelNames[k]||k)+': '+esc(v)+'</p>').join('')+'<h4>اندازه‌ها</h4>'+clean(c.measurements).map(([k,v])=>'<p>'+esc(k)+': '+esc(v)+'</p>').join('')+'<p>توضیحات: '+esc(o.notes||c.notes||'—')+'</p><hr><p>مبلغ کل: '+fmt(o.price)+' افغانی</p><p>پیش‌پرداخت: '+fmt(o.advance)+' افغانی</p><b>باقی‌مانده: '+fmt(o.balance)+' افغانی</b><hr><p style="text-align:center">'+esc(p.address||'')+'<br>'+esc(p.phone||'')+'</p>';
 const w=window.open('','_blank');if(!w)return toast('اجازه بازکردن پنجره چاپ داده نشد');
 w.document.write('<!doctype html><html dir="rtl"><meta charset="utf-8"><title>چاپ سفارش</title><style>body{font-family:Tahoma,Arial;width:280px;margin:12px auto;font-size:13px;line-height:1.8}h3,h4{text-align:center}p{margin:5px 0}@media print{body{width:auto;margin:0}}</style><body>'+body+'<script>window.onload=()=>window.print()<\\/script></body></html>');w.document.close();
};