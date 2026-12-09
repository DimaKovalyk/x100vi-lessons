"""Build the Telegram Mini App (single static page) from the Lesson 1 drawings in make_guide.py."""
import os, html as H
import make_guide as G  # builds top/front/back/dials/settings

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'miniapp')
os.makedirs(OUT, exist_ok=True)

checks = ''.join(
    f'<label class="chk"><input type="checkbox" data-k="s{i}"><span class="tick"></span>'
    f'<span class="ct"><b>{H.escape(a)}</b> → {H.escape(b)}<small>{H.escape(c)}</small></span></label>'
    for i, (a, b, c) in enumerate(G.settings))

hw = [
    'Set the four dials to auto (see "Top") and do the settings above.',
    'Photograph one subject at <b>f/2, f/4 and f/8</b>. At home, compare the backgrounds.',
    'In bright sun, take the same shot with the exposure dial at <b>0</b>, then at <b>−⅔</b>. Look at the sky.',
    'For every person: one shot as usual, then <b>two steps closer and crouched</b> to their eye level.',
    'Send the best 10–30 to Matthew <b>as files</b> (see "Send photos") and write "review my photos".',
]
hws = ''.join(f'<label class="chk"><input type="checkbox" data-k="h{i}"><span class="tick"></span><span class="ct">{t}</span></label>'
              for i, t in enumerate(hw))

def fig(svg, cap):
    return f'<figure class="dia" onclick="zoom(this)">{svg}<figcaption>{cap} · tap to enlarge</figcaption></figure>'

page = f'''<!doctype html><html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>X100VI Lessons</title>
<script src="https://telegram.org/js/telegram-web-app.js"></script>
<style>
:root {{ --bg: var(--tg-theme-bg-color, #fff); --tx: var(--tg-theme-text-color, #212529);
  --hint: var(--tg-theme-hint-color, #868e96); --card: var(--tg-theme-secondary-bg-color, #f1f3f5);
  --acc: {G.OR}; --blue: {G.BL}; }}
* {{ box-sizing: border-box; -webkit-tap-highlight-color: transparent; }}
body {{ margin: 0; background: var(--bg); color: var(--tx); font: 16px/1.45 -apple-system, system-ui, sans-serif; }}
main {{ padding: 14px 16px 40px; max-width: 760px; margin: 0 auto; }}
h1 {{ font-size: 25px; margin: 2px 0 6px; letter-spacing: -.3px; }}
h2 {{ font-size: 19px; margin: 26px 0 8px; padding-bottom: 4px; border-bottom: 3px solid var(--acc); }}
h3 {{ margin: 6px 0 2px; font-size: 16px; }}
.kick {{ color: var(--acc); font-weight: 700; font-size: 12px; letter-spacing: 1.4px; text-transform: uppercase; }}
.lead {{ color: var(--hint); margin: 0 0 8px; }}
.view {{ display: none; }} .view.on {{ display: block; }}
.card {{ display: block; background: var(--card); border-radius: 14px; padding: 14px 16px; margin: 10px 0;
  color: inherit; text-decoration: none; }}
.card b {{ font-size: 17px; }} .card small {{ display: block; color: var(--hint); }}
.card.off {{ opacity: .45; }}
.pill {{ float: right; font-size: 12px; background: var(--acc); color: #fff; border-radius: 99px; padding: 2px 9px; margin-top: 2px; }}
.chips {{ position: sticky; top: 0; z-index: 5; background: var(--bg); display: flex; gap: 6px; overflow-x: auto;
  padding: 8px 0; margin: 0 -2px; scrollbar-width: none; }}
.chips a {{ flex: none; padding: 6px 12px; border-radius: 99px; background: var(--card); color: var(--tx);
  text-decoration: none; font-size: 14px; }}
.dia {{ margin: 8px 0; background: #fff; border-radius: 12px; padding: 6px; }}
.dia svg {{ width: 100%; height: auto; display: block; }}
.dia figcaption {{ text-align: center; font-size: 12px; color: #868e96; }}
.lab {{ font-size: 17px; font-weight: 700; }} .sub {{ font-size: 13.5px; fill: #495057; }}
.cap {{ font-size: 15px; fill: #868E96; font-style: italic; }} .dialtxt {{ font-size: 15px; font-weight: 700; fill: {G.INK}; }}
.dialtxt2 {{ font-size: 11px; fill: #495057; }} .ring {{ font-size: 13px; fill: {G.OR}; font-weight: 700; }}
.lcd {{ font-size: 17px; fill: #ADB5BD; }} .btn {{ font-size: 13px; font-weight: 700; fill: {G.INK}; }}
.legend {{ font-size: 13px; color: var(--hint); }} .legend i {{ display: inline-block; width: 10px; height: 10px; border-radius: 50%; margin: 0 4px 0 10px; }}
.dials {{ display: grid; grid-template-columns: 1fr 1fr; gap: 10px; }}
@media (max-width: 420px) {{ .dials {{ grid-template-columns: 1fr; }} }}
.dial {{ background: var(--card); border-radius: 12px; padding: 10px; }}
.dial svg {{ width: 150px; display: block; margin: 0 auto; background: #fff; border-radius: 50%; }}
.dial h3 {{ text-align: center; }} .dial p {{ margin: 3px 0; font-size: 14px; }} .now {{ text-align: center; color: var(--acc); }}
.box {{ background: rgba(247,103,7,.12); border-left: 4px solid var(--acc); border-radius: 6px; padding: 10px 12px; margin: 12px 0; }}
.box.blue {{ background: rgba(28,126,214,.12); border-left-color: var(--blue); }}
.chk {{ display: flex; gap: 12px; align-items: flex-start; background: var(--card); border-radius: 12px; padding: 11px 12px; margin: 7px 0; }}
.chk input {{ display: none; }}
.tick {{ flex: none; width: 24px; height: 24px; border-radius: 7px; border: 2px solid var(--hint); margin-top: 1px; }}
.chk input:checked + .tick {{ background: var(--acc); border-color: var(--acc); }}
.chk input:checked + .tick::after {{ content: "✓"; color: #fff; display: block; text-align: center; font-weight: 800; line-height: 20px; }}
.chk input:checked ~ .ct {{ opacity: .55; }}
.ct small {{ display: block; color: var(--hint); font-size: 13px; }}
.prog {{ height: 8px; border-radius: 9px; background: var(--card); overflow: hidden; margin: 6px 0; }}
.prog i {{ display: block; height: 100%; background: var(--acc); width: 0; transition: width .3s; }}
ol.steps {{ padding-left: 22px; }} ol.steps li {{ margin: 6px 0; }}
.small {{ font-size: 13px; color: var(--hint); }}
#zoom {{ display: none; position: fixed; inset: 0; z-index: 50; background: #fff; overflow: auto; }}
#zoom.on {{ display: block; }} #zoom svg {{ width: 230%; height: auto; display: block; }}
#zoom button {{ position: fixed; top: 10px; right: 10px; z-index: 51; border: 0; border-radius: 99px; padding: 8px 14px;
  background: #212529; color: #fff; font-size: 15px; }}
</style></head><body>

<div id="zoom"><button onclick="unzoom()">Close ✕</button><div id="zin"></div></div>

<main>
<!-- HOME -->
<section class="view on" id="v-home">
<div class="kick">Fujifilm X100VI</div>
<h1>Camera lessons</h1>
<p class="lead">One lesson a week. Do the homework, send Matthew your photos, get a review and the next lesson.</p>
<a class="card" href="#l1"><span class="pill" id="l1pill">Now</span><b>1 · The four dials</b><small>Where everything is, full auto, the 9 settings to fix</small></a>
<a class="card" href="#send"><b>📤 Send photos for review</b><small>How to send them so Matthew can see your settings</small></a>
<div class="card off"><b>2 · Focus for moving kids</b><small>Unlocks after Lesson 1 homework</small></div>
<div class="card off"><b>3 · Light</b><small>Golden hour, backlight, window light</small></div>
<div class="card off"><b>4 · Film simulations</b><small>Classic Chrome, Classic Neg, your own recipe</small></div>
<div class="card off"><b>5 · Composition</b><small>Closer, lower, thirds, layers</small></div>
<div class="card off"><b>6 · Editing in Lightroom</b><small>RAW basics on your best shots</small></div>
</section>

<!-- LESSON 1 -->
<section class="view" id="v-l1">
<div class="kick">Lesson 1</div>
<h1>The four dials that control everything</h1>
<p class="lead">Every important setting is on a physical dial. Learn these four and you control the camera.</p>
<div class="legend"><i style="background:{G.OR}"></i>Lesson 1 dials<i style="background:{G.BL}"></i>Every day<i style="background:{G.GR}"></i>Good to know</div>
<nav class="chips"><a href="#l1-top">Top</a><a href="#l1-front">Front</a><a href="#l1-back">Back</a><a href="#l1-dials">Dials</a><a href="#l1-set">Settings</a><a href="#l1-hw">Homework</a></nav>

<h2 id="l1-top">Top</h2>
{fig(G.top, 'Top of the camera')}
<div class="box"><b>Full auto</b> = aperture ring <b>A</b>, shutter dial <b>A</b>, ISO <b>A</b>, exposure dial <b>0</b>. Start every walk this week like that.</div>

<h2 id="l1-front">Front</h2>
{fig(G.front, 'Front of the camera')}
<p class="small">The viewfinder lever switches between the <b>optical</b> finder (real world through glass) and the <b>electronic</b> one
(shows exactly how the photo will look). Use the electronic one for now: you see the brightness before you shoot.</p>

<h2 id="l1-back">Back</h2>
{fig(G.back, 'Back of the camera')}

<h2 id="l1-dials">The four dials up close</h2>
<div class="dials">{G.dials}</div>
<div class="box blue"><b>Next step: aperture priority.</b> When full auto feels easy, turn the lens ring from A to <b>f/2.8</b>.
You choose the background blur and the camera does the rest.</div>

<h2 id="l1-set">Set these once (10 minutes)</h2>
<p class="small">These fix the mistakes in your first 764 photos: white skies, blurry kids, crooked horizons, orange indoor shots. Tap to tick.</p>
<div class="prog"><i id="pset"></i></div>
{checks}

<h2 id="l1-hw">Homework: one 30-minute walk</h2>
<div class="prog"><i id="phw"></i></div>
{hws}
<div class="box"><b>Three habits worth more than any setting:</b> two steps closer · down to the kids' eye level · 3 shots, then change something.</div>
<p class="small">Drawings are simplified for learning. Official numbered diagrams: Fujifilm X100VI manual → Before You Begin → Parts of the Camera.</p>
</section>

<!-- SEND -->
<section class="view" id="v-send">
<div class="kick">Homework</div>
<h1>Send photos for review</h1>
<p class="lead">Matthew reads the settings saved inside each photo (shutter, aperture, ISO, exposure dial) to tell you what went wrong.
That only works if Telegram doesn't compress them.</p>
<h2>Once: camera setting</h2>
<p>Your camera's photos are about 20 MB each, too big for a Telegram bot. Let the camera send a small 3 MP copy to your phone instead.
The full-size original stays on the card for the Mac.</p>
<label class="chk"><input type="checkbox" data-k="c0"><span class="tick"></span><span class="ct"><b>Resize Image for Smartphone → ON (3M)</b>
<small>MENU → Network/USB Setting → Bluetooth/Smartphone Setting</small></span></label>
<h2>Every time, in Matthew's chat</h2>
<ol class="steps">
<li>Tap <b>📎</b> (the paperclip).</li>
<li>Tap <b>File</b> at the bottom. <b>Not</b> Gallery.</li>
<li>Choose <b>Photo or Video</b>, pick 10–30 shots from the camera, send.</li>
<li>Write <b>"review my photos"</b>.</li>
</ol>
<div class="box"><b>Why not Gallery?</b> Gallery shrinks the photo and deletes the camera settings. The review gets much weaker.</div>
<div class="box blue">You get back: what works, what to fix, the settings that caused it, and which of the shots are keepers.</div>
<p><a class="card" href="#" onclick="openChat();return false"><b>Open Matthew's chat ›</b></a></p>
</section>
</main>

<script>
const tg = window.Telegram && Telegram.WebApp;
if (tg) {{ tg.ready(); tg.expand(); try {{ tg.setHeaderColor('bg_color'); }} catch(e) {{}} }}
// ---- storage: Telegram CloudStorage (syncs across your devices) with localStorage fallback
const cloud = tg && tg.CloudStorage && tg.isVersionAtLeast && tg.isVersionAtLeast('6.9') ? tg.CloudStorage : null;
function load(cb) {{
  let local = {{}}; try {{ local = JSON.parse(localStorage.getItem('x100') || '{{}}'); }} catch(e) {{}}
  if (!cloud) return cb(local);
  cloud.getItem('x100', (err, v) => {{ try {{ cb(v ? JSON.parse(v) : local); }} catch(e) {{ cb(local); }} }});
}}
function save(s) {{ const j = JSON.stringify(s); localStorage.setItem('x100', j); if (cloud) cloud.setItem('x100', j); }}
let state = {{}};
const boxes = [...document.querySelectorAll('.chk input')];
function prog() {{
  for (const [p, id] of [['s','pset'],['h','phw']]) {{
    const b = boxes.filter(x => x.dataset.k[0] === p);
    document.getElementById(id).style.width = (100 * b.filter(x => x.checked).length / b.length) + '%';
  }}
  const lb = boxes.filter(x => 'sh'.includes(x.dataset.k[0])); const done = lb.filter(x => x.checked).length;
  document.getElementById('l1pill').textContent = done === lb.length ? 'Done ✓' : done ? done + '/' + lb.length : 'Now';
}}
load(s => {{ state = s || {{}}; boxes.forEach(b => b.checked = !!state[b.dataset.k]); prog(); }});
boxes.forEach(b => b.addEventListener('change', () => {{
  state[b.dataset.k] = b.checked; save(state); prog();
  if (tg && tg.HapticFeedback) tg.HapticFeedback.impactOccurred('light');
}}));
// ---- routing
function route() {{
  const h = location.hash.slice(1) || 'home';
  const v = h.startsWith('l1') ? 'l1' : (h === 'send' ? 'send' : 'home');
  document.querySelectorAll('.view').forEach(x => x.classList.toggle('on', x.id === 'v-' + v));
  if (h.startsWith('l1-')) {{ const el = document.getElementById(h); if (el) el.scrollIntoView({{behavior:'smooth'}}); }}
  else window.scrollTo(0, 0);
  if (tg) {{ v === 'home' ? tg.BackButton.hide() : tg.BackButton.show(); }}
}}
if (tg) tg.BackButton.onClick(() => {{ location.hash = ''; }});
window.addEventListener('hashchange', route); route();
// ---- diagram zoom
function zoom(f) {{ document.getElementById('zin').innerHTML = f.querySelector('svg').outerHTML;
  const z = document.getElementById('zoom'); z.classList.add('on'); z.scrollLeft = 0; }}
function unzoom() {{ document.getElementById('zoom').classList.remove('on'); }}
function openChat() {{ if (tg) tg.close(); }}
</script>
</body></html>'''

open(os.path.join(OUT, 'index.html'), 'w').write(page)
print('miniapp ok', len(page) // 1024, 'KB')
