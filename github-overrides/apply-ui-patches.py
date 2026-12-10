from pathlib import Path
import re, shutil

root = Path(".")
assets = root / "app/src/main/assets/tailoryaar"
appjs = assets / "app.js"
css = assets / "style.css"
java = root / "app/src/main/java/com/omid/tailoryaar/MainActivity.java"

# Put the approved sewing-machine app icon inside the WebView assets.
icon = root / ".github/assets/khiyatyar-icon.png"
if not icon.exists():
    raise SystemExit("Approved launcher icon is missing: .github/assets/khiyatyar-icon.png")
shutil.copyfile(icon, assets / "khiyatyar-icon.png")

# Show the sewing-machine icon instead of the check mark in the top bar.
js = appjs.read_text(encoding="utf-8")
old = "$('logoMark').textContent=db.profile.logo?'✓':'خ';"
new = "$('logoMark').innerHTML='<img src=\"khiyatyar-icon.png\" alt=\"\">';"
if old not in js:
    raise SystemExit("Could not locate the top-bar checkmark assignment.")
js = js.replace(old, new, 1)
old_home = "$('homeLogo').innerHTML=db.profile.logo?\x60<img src=\"\x24{db.profile.logo}\" style=\"width:100%;height:100%;object-fit:cover;border-radius:16px\">\x60:'خ';"
new_home = "$('homeLogo').innerHTML=db.profile.logo?\x60<img src=\"\x24{db.profile.logo}\" style=\"width:100%;height:100%;object-fit:cover;border-radius:16px\">\x60:'<img src=\"khiyatyar-icon.png\" alt=\"\">';"
if old_home in js:
    js = js.replace(old_home, new_home, 1)
else:
    # Do not fail if the template literal has a different formatting; topbar icon is still patched.
    print("Home-logo fallback not matched; leaving it unchanged.")
appjs.write_text(js, encoding="utf-8")

# Add navigation history and the JS entry point used by Android Back.
nav = Path("github-overrides/navigation.js").read_text(encoding="utf-8")
with appjs.open("a", encoding="utf-8") as f:
    f.write("\\n\\n" + nav + "\\n")

# Header spacing, larger logo, larger total-debt number and full-page settings.
styles = """
.topbar{height:82px;padding-top:8px;padding-bottom:4px;top:0}
.logo{overflow:hidden;padding:0}
.logo img{display:block;width:100%;height:100%;object-fit:cover;border-radius:inherit}
.home-logo{overflow:hidden}
.home-logo img{display:block;width:100%;height:100%;object-fit:cover;border-radius:inherit}
#totalDebt{font-size:32px!important;font-weight:900;line-height:1.25}
.debt-total{padding:19px 20px}
.settings-detail:not([hidden]){display:block!important;position:static!important;inset:auto!important;width:100%!important;min-height:calc(100dvh - 100px);max-height:none!important;overflow:visible!important;transform:none!important;border:0!important;border-radius:0!important;box-shadow:none!important;background:transparent!important;padding:0!important;margin:0!important}
@media(max-width:700px){.topbar{height:80px;padding-top:8px}.logo{width:44px;height:44px}.home-logo{width:72px;height:72px}}
"""
with css.open("a", encoding="utf-8") as f:
    f.write("\\n" + styles + "\\n")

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
end_marker = "\\n }\\n @Override public void onRequestPermissionsResult"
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
