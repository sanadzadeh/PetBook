'use strict';
(function(){
 const menu=document.getElementById('staff-menu'),more=document.getElementById('staff-more'),nav=document.getElementById('nav'),app=document.getElementById('app');
 const tabs=[...document.querySelectorAll('[data-staff-page]')];
 const compact=window.matchMedia('(width < 900px)');
 function toggle(open){menu.hidden=compact.matches?!open:false;more.setAttribute('aria-expanded',String(compact.matches&&open));}
 function adapt(){toggle(false);}
 if(compact.addEventListener)compact.addEventListener('change',adapt);else compact.addListener(adapt);adapt();
 function sync(){const active=nav.querySelector('button.active');const name=active?.textContent.replace(/\s*\(\d+\)$/,'').trim();for(const tab of tabs){if(tab.dataset.staffPage===name)tab.setAttribute('aria-current','page');else tab.removeAttribute('aria-current');}if(name&&!tabs.some(t=>t.dataset.staffPage===name))more.setAttribute('aria-current','page');else more.removeAttribute('aria-current');}
 function labels(){for(const table of app.querySelectorAll('.tablewrap table')){const headings=[...table.querySelectorAll('thead th')].map(h=>h.textContent.trim());for(const row of table.querySelectorAll('tbody tr')){for(const [i,cell] of [...row.cells].entries())if(cell.colSpan===1)cell.dataset.label=headings[i]||'';}}}
 function top(){window.scrollTo({top:0,behavior:'auto'});}
 more.addEventListener('click',()=>toggle(menu.hidden));document.getElementById('staff-close').addEventListener('click',()=>{toggle(false);more.focus();});
 for(const tab of tabs)tab.addEventListener('click',()=>{if(typeof window.go==='function'){toggle(false);window.go(tab.dataset.staffPage);top();}});
 nav.addEventListener('click',e=>{if(e.target.closest('button')){toggle(false);top();}});
 document.addEventListener('keydown',e=>{if(compact.matches&&e.key==='Escape'&&!menu.hidden){toggle(false);more.focus();}});
 document.addEventListener('click',e=>{if(compact.matches&&!menu.hidden&&!menu.contains(e.target)&&!more.contains(e.target))toggle(false);});
 new MutationObserver(sync).observe(nav,{childList:true,subtree:true});
 new MutationObserver(labels).observe(app,{childList:true,subtree:true});
 sync();labels();
})();