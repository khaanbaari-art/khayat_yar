(()=>{ 
 const originalGo=window.go;
 const pageStack=[];
 let currentPage=document.querySelector('.page.active')?.id||'home';
 window.go=function(page){
  if(page!==currentPage){pageStack.push(currentPage);currentPage=page;if(page==='settings'){settingsStack.length=0;currentSettings='home';}}
  originalGo(page);
 };
 const originalShow=window.showSettings;
 const settingsStack=[];
 let currentSettings='home';
 window.showSettings=function(which){
  if(which!==currentSettings){settingsStack.push(currentSettings);currentSettings=which;}
  originalShow(which);
 };
 window.handleAndroidBack=function(){
  const drawer=document.getElementById('drawer'),scrim=document.getElementById('scrim');
  if(drawer?.classList.contains('open')){drawer.classList.remove('open');scrim?.classList.remove('show');return true;}
  if(document.querySelector('.page.active')?.id==='settings' && currentSettings!=='home'){
   currentSettings=settingsStack.pop()||'home';originalShow(currentSettings);return true;
  }
  if(currentPage!=='home'){
   const prev=pageStack.pop()||'home';currentPage=prev;originalGo(prev);return true;
  }
  return false;
 };
})();