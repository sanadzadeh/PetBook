'use strict';
(function(){
 const button=document.getElementById('mobile-fullscreen');
 const root=document.documentElement;
 if(document.fullscreenEnabled && typeof root.requestFullscreen==='function'){
  button.hidden=false;
  button.addEventListener('click',async()=>{
   try{if(document.fullscreenElement)await document.exitFullscreen();else await root.requestFullscreen();}
   catch(e){if(button.classList.contains('fullscreen-icon')){button.title='Full screen unavailable';button.setAttribute('aria-label','Full screen unavailable')}else button.textContent='Full screen unavailable';}
  });
  document.addEventListener('fullscreenchange',()=>{const label=document.fullscreenElement?'Exit full screen':'Enter full screen';if(button.classList.contains('fullscreen-icon')){button.title=label;button.setAttribute('aria-label',label)}else button.textContent=document.fullscreenElement?'Exit full screen':'Full screen';});
 }
})();
