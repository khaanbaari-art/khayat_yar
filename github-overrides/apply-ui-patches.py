from pathlib import Path
import re, shutil

root = Path(".")
assets = root / "app/src/main/assets/tailoryaar"
appjs = assets / "app.js"
css = assets / "style.css"
java = root / "app/src/main/java/com/omid/tailoryaar/MainActivity.java"

# Preserve the tailor-selected logo in the home screen. The app launcher icon
# remains separate and is never substituted for a tailor's own logo.
js = appjs.read_text(encoding="utf-8")
appjs.write_text(js, encoding="utf-8")

# Add navigation history and the JS entry point used by Android Back.
nav = Path("github-overrides/navigation.js").read_text(encoding="utf-8")
with appjs.open("a", encoding="utf-8") as f:
    f.write("\n\n" + nav + "\n")

# Settings folders and details must behave as separate full-page views.
js = appjs.read_text(encoding="utf-8")
pattern = r"function showSettings\(which\)\{[^}]*\}"
replacement = "function showSettings(which){const home=which==='home';Object.values(settingsViews).forEach(id=>$(id).hidden=true);$(settingsViews[which]||settingsViews.home).hidden=false;$('settingsHome').hidden=!home;document.getElementById('settings').classList.toggle('settings-subpage',!home);window.scrollTo(0,0)}"
js, count = re.subn(pattern, lambda m: replacement, js, count=1)
if count != 1:
    raise SystemExit("Could not patch the settings page switcher.")
appjs.write_text(js, encoding="utf-8")

# Move the top bar slightly down, remove only its small brand logo,
# enlarge the tailor-selected home logo, and enlarge each debtor's own balance.
# Do not enlarge the aggregate total at #totalDebt.
styles = """
.topbar{height:78px;top:8px;margin-top:8px}
.brand .logo{display:none!important}
.home-logo{width:92px;height:92px;overflow:hidden;border-radius:22px}
.home-logo img{display:block;width:100%;height:100%;object-fit:cover;border-radius:inherit}
#debtList .item-card p b{font-size:18px!important;font-weight:900;line-height:1.4;color:var(--ink)}
#settingsHome[hidden]{display:none!important}
#settings.settings-subpage>.page-title{display:none!important}
#settings.settings-subpage>.settings-detail:not([hidden]){display:block!important;position:relative!important;inset:auto!important;width:100%!important;min-height:calc(100dvh - 150px);max-height:none!important;height:auto!important;overflow:visible!important;transform:none!important;border:0!important;border-radius:0!important;box-shadow:none!important;background:transparent!important;padding:0 0 36px!important;margin:0!important}
#settings.settings-subpage{min-height:calc(100dvh - 74px)}
#settings.settings-subpage .settings-detail-head{margin-top:0;padding-top:4px}
@media(max-width:700px){.topbar{height:76px;top:6px;margin-top:6px}.home-logo{width:82px;height:82px}}
"""
with css.open("a", encoding="utf-8") as f:
    f.write("\n" + styles + "\n")

# Improve readability of debtor names and customer measurement fields.
styles += """
#debtList .item-card h3{font-size:23px!important;font-weight:900!important;line-height:1.45;color:var(--ink)}
#measureFields label{font-size:13px!important;font-weight:800;line-height:1.5}
#measureFields .measure-input{font-size:15px!important;font-weight:700;min-height:46px;padding:12px 13px}
@media(max-width:700px){#debtList .item-card h3{font-size:22px!important}#measureFields label{font-size:13px!important}#measureFields .measure-input{font-size:15px!important}}
"""

# Android back button delegates to the app's page/settings history.
src = java.read_text(encoding="utf-8")
src = src.replace("import java.io.*;", "import java.io.*; import android.graphics.Bitmap; import android.graphics.BitmapFactory; import android.util.Base64;")
old_back = "@Override public void onBackPressed(){if(webView!=null&&webView.canGoBack())webView.goBack();else super.onBackPressed();}"
new_back = """@Override public void onBackPressed(){if(webView!=null){webView.evaluateJavascript("(function(){return !!(window.handleAndroidBack&&window.handleAndroidBack())})()",value->{if(!"true".equals(value))MainActivity.super.onBackPressed();});}else super.onBackPressed();}"""
if old_back not in src:
    raise SystemExit("Could not locate Android onBackPressed method.")
src = src.replace(old_back, new_back, 1)

# Replace the text-only printer bridge with logo-capable ESC/POS raster printing.
start = src.find("@JavascriptInterface public void printText(String text){")
end_marker = "\n }\n @Override public void onRequestPermissionsResult"
end = src.find(end_marker, start)
if start < 0 or end < 0:
    raise SystemExit("Could not locate the Bluetooth print bridge boundary.")
printer = """@JavascriptInterface public void printText(String text){sendPrint("",text);}
  @JavascriptInterface public void printReceipt(String logoData,String text){sendPrint(logoData,text);}
  private void sendPrint(String logoData,String text){new Thread(()->{try{
   if(socket==null||!socket.isConnected()){js("onPrinterStatus","ابتدا چاپگر را وصل کنید");return;}
   OutputStream out=socket.getOutputStream();out.write(new byte[]{0x1B,0x40});
   if(logoData!=null&&logoData.startsWith("data:image/")&&logoData.contains(",")){
    byte[] raw=Base64.decode(logoData.substring(logoData.indexOf(',')+1),Base64.DEFAULT);
    Bitmap original=BitmapFactory.decodeByteArray(raw,0,raw.length);
    if(original!=null){
     int width=Math.min(384,original.getWidth());int height=Math.max(1,(int)((double)original.getHeight()*width/original.getWidth()));
     Bitmap bmp=Bitmap.createScaledBitmap(original,width,height,true);int bytesPerRow=(width+7)/8;
     for(int top=0;top<height;top+=256){int band=Math.min(256,height-top);byte[] header={0x1D,0x76,0x30,0,(byte)(bytesPerRow&255),(byte)((bytesPerRow>>8)&255),(byte)(band&255),(byte)((band>>8)&255)};out.write(header);
      byte[] pixels=new byte[bytesPerRow*band];for(int y=0;y<band;y++)for(int x=0;x<width;x++){int color=bmp.getPixel(x,top+y);int gray=(android.graphics.Color.red(color)*30+android.graphics.Color.green(color)*59+android.graphics.Color.blue(color)*11)/100;if(gray<160)pixels[y*bytesPerRow+x/8]|=(byte)(0x80>>(x%8));}out.write(pixels);
     }out.write(10);if(bmp!=original)bmp.recycle();original.recycle();
    }
   }
   out.write(text.getBytes("UTF-8"));out.write(new byte[]{10,10,10,0x1D,0x56,0x00});out.flush();js("onPrinterStatus","رسید به چاپگر فرستاده شد");
  }catch(Exception e){js("onPrinterStatus","خطا در چاپ: "+e.getMessage());}}).start();}
"""
src = src[:start] + printer + src[end:]
java.write_text(src, encoding="utf-8")
print("Applied header, icon, Android Back, printer logo, debt amount and full-page settings patches.")


# Add a user-editable shop slogan to the profile settings and persist it with profile data.
slogan_ui = r"""
(function(){
 function addSloganField(){
  const address=document.getElementById('shopAddressInput');
  if(!address||document.getElementById('shopSloganInput'))return;
  const field=document.createElement('label');
  field.id='shopSloganField';
  field.style.cssText='display:block;margin-top:12px';
  field.innerHTML='<span>شعار خیاطی</span><input id="shopSloganInput" type="text" maxlength="100" placeholder="ظرافت در دوخت زیبایی در پوشش">';
  address.parentElement.insertAdjacentElement('afterend',field);
  const input=document.getElementById('shopSloganInput');
  input.value=(db.profile&&db.profile.slogan)||'ظرافت در دوخت زیبایی در پوشش';
  input.addEventListener('input',()=>{db.profile=db.profile||{};db.profile.slogan=input.value;});
  const saveButtons=[...document.querySelectorAll('button')].filter(b=>/ذخیره/.test(b.textContent||''));
  saveButtons.forEach(b=>b.addEventListener('click',()=>{db.profile=db.profile||{};db.profile.slogan=input.value;saveLocal();},true));
 }
 addSloganField();
 new MutationObserver(addSloganField).observe(document.body,{childList:true,subtree:true});
})();
"""
with appjs.open("a", encoding="utf-8") as f:
    f.write("\n\n" + slogan_ui + "\n")
