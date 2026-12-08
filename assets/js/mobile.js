'use strict';
(function(){
 const button=document.getElementById('mobile-fullscreen');
 const root=document.documentElement;
 if(document.fullscreenEnabled && typeof root.requestFullscreen==='function'){
  button.hidden=false;
  button.addEventListener('click',async()=>{
   try{if(document.fullscreenElement)await document.exitFullscreen();else await root.requestFullscreen();}
   catch(e){button.textContent='Full screen unavailable';}
  });
  document.addEventListener('fullscreenchange',()=>{button.textContent=document.fullscreenElement?'Exit full screen':'Full screen';});
 }
})();
