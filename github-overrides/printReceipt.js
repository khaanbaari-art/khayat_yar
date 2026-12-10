window.printReceipt=(id,type)=>{
 let o=db.orders.find(x=>x.id===id);if(!o)return toast('سفارش پیدا نشد');
 let c=o.snapshot?.customer||db.customers.find(x=>x.id===o.customerId)||{measurements:{},models:{}};
 let p=o.snapshot?.shop||db.profile;const isTailor=type==='tailor';
 const logo=p.logo||'';
 const measurements=Object.entries(c.measurements||{}).filter(([k,v])=>String(v??'').trim()!=='').map(([k,v])=>`${k}: ${v}`).join('\n')||'ثبت نشده';
 const models=Object.entries(c.models||{}).filter(([k,v])=>String(v??'').trim()!=='').map(([k,v])=>`${({sleeve:'مدل آستین',collar:'مدل یقه',pocket:'مدل کیسه',skirt:'مدل دامن'})[k]||k}: ${v}`).join('\n')||'ثبت نشده';
 let plain;
 if(isTailor){
  plain=`رسید خیاط\n${'='.repeat(24)}\nنام مشتری: ${c.name||o.customerName||'—'}\nشماره تماس: ${c.phone||o.customerPhone||'—'}\nشماره سفارش: ${o.no||'—'}\n\nاندازه‌ها\n${measurements}\n\nمدل‌ها\n${models}\n\nیادداشت: ${c.notes||o.notes||'—'}\n${'='.repeat(24)}\n`;
 }else{
  plain=`${p.name||'خیاطی'}\n${p.phone||''}\n${'='.repeat(24)}\nرسید مشتری\nشماره سفارش: ${o.no||'—'}\nتاریخ ثبت: ${jalaliDate(o.date)}\nتاریخ تحویل: ${jalaliDate(o.delivery)}\nشرح سفارش: ${o.notes||'دوخت لباس'}\nقیمت کل: ${fmt(o.price)} افغانی\nپیش‌پرداخت: ${fmt(o.advance)} افغانی\nباقی‌مانده: ${fmt(o.balance)} افغانی\n${'='.repeat(24)}\n${p.address||''}\n`;
 }
 if(window.AndroidTailor&&AndroidTailor.printText){AndroidTailor.printText(plain);return;}
 let w=window.open('','_blank');if(!w)return toast('اجازه بازکردن پنجره چاپ داده نشد');
 const body=isTailor?`<h2>رسید خیاط</h2><hr><b>نام مشتری:</b> ${esc(c.name||o.customerName||'—')}<br><b>شماره تماس:</b> ${esc(c.phone||o.customerPhone||'—')}<br><b>شماره سفارش:</b> ${fmt(o.no||'—')}<h3>اندازه‌ها</h3>${Object.entries(c.measurements||{}).map(([k,v])=>`<p>${esc(k)}: ${esc(v||'—')}</p>`).join('')}<h3>مدل‌ها</h3>${Object.entries(c.models||{}).map(([k,v])=>`<p>${esc(({sleeve:'مدل آستین',collar:'مدل یقه',pocket:'مدل کیسه',skirt:'مدل دامن'})[k]||k)}: ${esc(v||'—')}</p>`).join('')}<p>یادداشت: ${esc(c.notes||o.notes||'—')}</p>`:`${logo?`<div style="text-align:center"><img src="${logo}" style="max-width:90px;max-height:90px;object-fit:contain"></div>`:''}<h2 style="text-align:center">${esc(p.name||'خیاطی')}</h2><p style="text-align:center">${esc(p.phone||'')}</p><hr><h3>رسید مشتری · سفارش ${fmt(o.no||'—')}</h3><p>تاریخ ثبت: ${jalaliDate(o.date)}</p><p>تاریخ تحویل: ${jalaliDate(o.delivery)}</p><p>شرح سفارش: ${esc(o.notes||'دوخت لباس')}</p><hr><p>قیمت کل: ${fmt(o.price)} افغانی</p><p>پیش‌پرداخت: ${fmt(o.advance)} افغانی</p><b>باقی‌مانده: ${fmt(o.balance)} افغانی</b><hr><p style="text-align:center">${esc(p.address||'')}</p>`;
 w.document.write(`<!doctype html><html dir="rtl"><meta charset="utf-8"><title>${isTailor?'رسید خیاط':'رسید مشتری'}</title><style>body{font-family:Tahoma,Arial,sans-serif;width:280px;margin:12px auto;font-size:13px;line-height:1.8}h2,h3{text-align:center}p{margin:5px 0}@media print{body{width:auto;margin:0}}</style><body>${body}<script>window.onload=()=>window.print()<\/script></body></html>`);w.document.close();
};