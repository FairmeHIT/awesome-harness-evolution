const nav = [...document.querySelectorAll('aside nav a')]
const progress = document.getElementById('progress')
function update() {
  const max = document.documentElement.scrollHeight-innerHeight
  progress.style.width=(max?scrollY/max*100:0)+'%'
  const active = nav.findLast(a=>document.getElementById(a.hash.slice(1)).getBoundingClientRect().top<160)
  nav.forEach(a=>a.classList.toggle('active',a===active))
}
addEventListener('scroll',update,{passive:true})
new ResizeObserver(update).observe(document.body)
document.getElementById('print').onclick=()=>print()
