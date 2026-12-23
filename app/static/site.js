const menu = document.querySelector('.toggle')
const nav = document.querySelector('nav')
const more = document.querySelector('details')
function openMenu(open) {
  menu.setAttribute('aria-expanded', String(open))
  nav.classList.toggle('open', open)
  if (!open) more.open = false
}
menu.onclick = () => openMenu(!nav.classList.contains('open'))
document.addEventListener('keydown', e => {
  if (e.key !== 'Escape') return
  if (more.open) {
    more.open = false
    more.querySelector('summary').focus()
  } else if (nav.classList.contains('open')) {
    openMenu(false)
    menu.focus()
  }
})
document.addEventListener('click', e => {
  if (!more.contains(e.target)) more.open = false
  if (!nav.contains(e.target) && !menu.contains(e.target)) openMenu(false)
})
const form = document.querySelector('form')
if (form) {
  const button = form.querySelector('button')
  const status = form.querySelector('[role=status]')
  button.disabled = false
  if (new URLSearchParams(location.search).get('subject') === 'Resume request')
    form.elements.subject.value = 'Resume request'
  form.onsubmit = async event => {
    event.preventDefault()
    const data = Object.fromEntries(new FormData(form))
    if (!data.subject.trim()) delete data.subject
    form.querySelectorAll('label span').forEach(el => el.textContent = '')
    form.querySelectorAll('[aria-invalid]').forEach(el => el.removeAttribute('aria-invalid'))
    button.disabled = true
    status.textContent = 'Sending…'
    try {
      const response = await fetch(form.action, {
        method:'POST', headers:{'Content-Type':'application/json'}, body:JSON.stringify(data)
      })
      const result = await response.json()
      if (response.ok && result.success) {
        form.reset()
        status.textContent = result.message
      } else {
        status.textContent = result.error.message
        for (const [field, hint] of Object.entries(result.error.fields || {})) {
          document.getElementById(field+'-error').textContent = hint
          form.elements[field].setAttribute('aria-invalid','true')
        }
        form.querySelector('[aria-invalid]')?.focus()
      }
    } catch {
      status.textContent = 'Couldn’t confirm delivery. Check your connection and try again.'
    } finally { button.disabled = false }
  }
}

const canvas = document.querySelector('canvas')
if (canvas) {
  const ctx = canvas.getContext('2d')
  const motion = document.querySelector('.motion')
  const reduced = matchMedia('(prefers-reduced-motion: reduce)')
  let width, height, frame, last = 0, phase = 0, paused = reduced.matches
  const {sin,cos,PI} = Math
  function draw() {
    ctx.clearRect(0,0,width,height)
    const mobile = innerWidth <= 680
    const scale = Math.min(width/790,1.4)
    ctx.fillStyle = 'rgba(148, 163, 184, 0.22)'
    for(let x=0;x<width;x+=28) for(let y=10;y<height;y+=28) ctx.fillRect(x,y,1.5,1.5)
    for (const [a,b] of [[.31,.22],[.87,.21],[.43,.82],[.91,.69]]) {
      ctx.fillStyle = 'rgba(249, 115, 22, 0.28)'
      ctx.fillRect(a*width-4,b*height,9,1)
      ctx.fillRect(a*width,b*height-4,1,9)
    }
    // Sample a folded surface in depth order with soft light-mode slate & tangerine tones.
    const cols = Math.min(200,Math.floor(width/4))
    for (let row=0;row<72;row++) {
      const z=row/71
      const warm=z>.35
      ctx.fillStyle=warm ? (z>.78?'rgba(251, 146, 60, 0.35)':z>.56?'rgba(249, 115, 22, 0.26)':'rgba(234, 88, 12, 0.16)'):'rgba(148, 163, 184, 0.28)'
      const pulse=sin(phase+z*4)*.036
      const twist=cos(phase*.65+z*5)*.045
      for(let i=0;i<cols;i++) {
        const x=i/cols
        const u=mobile ? .16+x*.84 : x
        const wave=sin(u*8.7+z*3.9-1.85+pulse*7)
        const y=.52+(z-.5)*.28+(.135+.10*sin(z*PI))*wave+
          .088*cos(13*u-5*z+phase*.48)+twist
        const light=.5+.5*cos(z*16+u*5+phase)
        const size=(.85+light*.75+z*.65)*(mobile?.75:scale)
        ctx.globalAlpha=(warm?.55:.4)*(.55+light*.55)
        ctx.fillRect(x*width,y*height,size,size)
      }
    }
    ctx.globalAlpha=1
  }
  function animate(now) {
    if (now-last>45) {
      phase+=Math.min(now-last,100)*.00042
      draw()
      last=now
    }
    frame=requestAnimationFrame(animate)
  }
  function update() {
    cancelAnimationFrame(frame)
    motion.hidden=reduced.matches
    motion.textContent=paused?'▶':'Ⅱ'
    motion.setAttribute('aria-label',paused?'Play animation':'Pause animation')
    if (!paused && !document.hidden) frame=requestAnimationFrame(animate)
  }
  new ResizeObserver(()=>{
    const dpr=Math.min(devicePixelRatio,2)
    width=canvas.clientWidth
    height=canvas.clientHeight
    canvas.width=width*dpr
    canvas.height=height*dpr
    ctx.setTransform(dpr,0,0,dpr,0,0)
    draw()
  }).observe(canvas)
  motion.onclick=()=>{paused=!paused;update()}
  reduced.onchange=()=>{paused=reduced.matches;update()}
  document.addEventListener('visibilitychange',update)
  update()
}
