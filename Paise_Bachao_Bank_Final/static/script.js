document.addEventListener('DOMContentLoaded', () => {
  document.body.style.opacity = 0;
  setTimeout(()=>{ document.body.style.transition = 'opacity .8s'; document.body.style.opacity=1; }, 100);
  document.querySelectorAll('a').forEach(a=>{
    a.addEventListener('click', e=>{
      a.style.transform='scale(1.05)';
      setTimeout(()=> a.style.transform='', 200);
    });
  });
});
