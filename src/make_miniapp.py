"""Build the Telegram Mini App (single static page) from the Lesson 1 drawings in make_guide.py."""
import os, html as H
import make_guide as G  # builds top/front/back/dials/settings

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'miniapp')
os.makedirs(OUT, exist_ok=True)

from setup_data import SETUP, ESSENTIAL

def item(it, lesson=False):
    k, name, val, path, why, _ = it
    return (f'<label class="chk"><input type="checkbox" data-k="u:{k}"{' data-l="1"' if lesson else ''}><span class="tick"></span>'
            f'<span class="ct"><b>{H.escape(name)}</b> → <span class="val">{H.escape(val)}</span>'
            f'<small>{H.escape(path)}</small><em>{H.escape(why)}</em></span></label>')

checks = ''.join(item(it, True) for it in ESSENTIAL)

from recipes_data import RECIPES
def recipe(r):
    rows = ''.join(f'<tr><th>{H.escape(k)}</th><td>{H.escape(v)}</td></tr>' for k, v in r['rows'])
    slot = r['slot']; tag = slot if slot != 'spare' else 'Spare'
    save = (f'<label class="chk"><input type="checkbox" data-k="r:{r["key"]}"{' data-r="1"' if slot != 'spare' else ''}><span class="tick"></span>'
            f'<span class="ct"><b>Saved in {tag}</b><small>Name it "{H.escape(r["name"])}" with EDIT CUSTOM NAME</small></span></label>')
    return (f'<details class="rc"><summary><span class="slot">{tag}</span><b>{H.escape(r["name"])}</b>'
            f'<small>{H.escape(r["best"])}</small></summary>'
            f'<table class="rt">{rows}<tr><th>ISO dial</th><td>A (Auto up to 6400, as in your setup)</td></tr>'
            f'<tr><th>Exposure dial</th><td>{H.escape(r["ev"])}</td></tr></table>{save}'
            f'<p class="small">Recipe: Fuji X Weekly · <a href="{r["url"]}" target="_blank">original page ›</a></p></details>')
cy = ''.join(recipe(r) for r in RECIPES if r['group'] == 'cy')
bp = ''.join(recipe(r) for r in RECIPES if r['group'] == 'bp')

nsetup = sum(len(i) for _, i in SETUP)
setup_html = ''.join(f'<h2>{H.escape(g)}</h2>' + ''.join(item(it) for it in items) for g, items in SETUP)

hw = [
    'Set the four dials to auto (see "Top") and do the settings above.',
    'Photograph one subject at <b>f/2, f/4 and f/8</b>. At home, compare the backgrounds.',
    'In bright sun, take the same shot with the exposure dial at <b>0</b>, then at <b>−⅔</b>. Look at the sky.',
    'For every person: one shot as usual, then <b>two steps closer and crouched</b> to their eye level.',
    'Put the card in the MacBook Pro, wait for "Fuji import done", then tell Claude <b>"review my new Fuji photos"</b>.',
]
hws = ''.join(f'<label class="chk"><input type="checkbox" data-k="h{i}" data-l="1"><span class="tick"></span><span class="ct">{t}</span></label>'
              for i, t in enumerate(hw))

AUD = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'audio')
def player(src, title):
    import subprocess
    f = os.path.join(AUD, src); mins = '?'
    if os.path.exists(f):
        d = float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', f],
                                 capture_output=True, text=True).stdout or 0)
        mins = str(max(1, round(d / 60)))
    return (f'<div class="aud"><div class="at">🎧 <b>{title}</b> <small>{mins} min</small></div>'
            f'<audio controls preload="none" src="audio/{src}"></audio></div>')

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
.ct em {{ display: block; font-style: normal; font-size: 13px; margin-top: 3px; }}
.val {{ color: var(--acc); font-weight: 700; }}
.rc {{ background: var(--card); border-radius: 12px; margin: 9px 0; padding: 0 12px; }}
.rc summary {{ list-style: none; padding: 12px 0; cursor: pointer; }}
.rc summary::-webkit-details-marker {{ display: none; }}
.rc summary b {{ font-size: 17px; }} .rc summary small {{ display: block; color: var(--hint); font-size: 13px; margin-left: 46px; }}
.slot {{ display: inline-block; width: 38px; margin-right: 8px; text-align: center; border-radius: 8px; background: var(--acc); color: #fff;
  font-weight: 800; font-size: 14px; padding: 2px 0; }}
.rt {{ width: 100%; border-collapse: collapse; font-size: 14px; margin-bottom: 6px; }}
.rt th {{ text-align: left; color: var(--hint); font-weight: 600; font-size: 12px; padding: 5px 8px 5px 0; vertical-align: top; width: 42%; }}
.rt td {{ padding: 5px 0; font-weight: 700; border-bottom: 1px solid rgba(128,128,128,.15); }}
.rc .chk {{ background: var(--bg); }}
.aud {{ background: var(--card); border-radius: 12px; padding: 10px 12px; margin: 10px 0; }}
.aud audio {{ width: 100%; margin-top: 6px; }} .at small {{ color: var(--hint); }}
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
<p class="lead">One lesson at a time. Listen, do the homework walk, put the card in the MacBook Pro and ask Claude for a review. The next lesson is built on your photos.</p>
{player("00-welcome.mp3", "Welcome: how the course works")}
<a class="card" href="#l1"><span class="pill" id="l1pill">Now</span><b>1 · The four dials</b><small>Where everything is, full auto, the 9 settings to fix</small></a>
<a class="card" href="#setup"><span class="pill" id="setpill">0/{nsetup}</span><b>⚙️ Camera setup</b><small>Every setting to change once, incl. RAW, with the exact menu path</small></a>
<a class="card" href="#send"><b>📤 Photos and reviews</b><small>Card into the Pro → iCloud → review</small></a>
<div class="card off"><b>2 · Focus for moving kids</b><small>Unlocks after Lesson 1 homework</small></div>
<div class="card off"><b>3 · Light</b><small>Golden hour, backlight, window light</small></div>
<a class="card" href="#l4"><span class="pill" id="l4pill">0/7</span><b>4 · Film recipes</b><small>Cyprus and Budapest Christmas looks, saved to C1–C7</small></a>
<div class="card"><b>★ Bonus: 10 tips for better pictures</b><small>Perspective, angles, light and timing</small>{player("90-better-pictures.mp3", "Listen")}</div>
<div class="card off"><b>5 · Composition</b><small>Closer, lower, thirds, layers</small></div>
<div class="card off"><b>6 · Editing in Lightroom</b><small>RAW basics on your best shots</small></div>
</section>

<!-- LESSON 1 -->
<section class="view" id="v-l1">
<div class="kick">Lesson 1</div>
<h1>The four dials that control everything</h1>
<p class="lead">Every important setting is on a physical dial. Learn these four and you control the camera.</p>
{player("01-four-dials.mp3", "Lesson 1")}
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
<p class="small">The 10 that fix the mistakes in your first 764 photos: white skies, blurry kids, crooked horizons, orange indoor shots. Tap to tick. <a href="#setup">All {nsetup} settings ›</a></p>
<div class="prog"><i id="pset"></i></div>
{checks}

<h2 id="l1-hw">Homework: one 30-minute walk</h2>
<div class="prog"><i id="phw"></i></div>
{hws}
<div class="box"><b>Three habits worth more than any setting:</b> two steps closer · down to the kids' eye level · 3 shots, then change something.</div>
<p class="small">Drawings are simplified for learning. Official numbered diagrams: Fujifilm X100VI manual → Before You Begin → Parts of the Camera.</p>
</section>

<!-- LESSON 4 -->
<section class="view" id="v-l4">
<div class="kick">Lesson 4 · early, for Budapest</div>
<h1>Film recipes</h1>
<p class="lead">A recipe is a set of in-camera settings that makes your JPEGs look like a classic film: colour, contrast and grain baked in,
no editing. Your RAW file stays neutral, so you can always change your mind in Lightroom.</p>
{player("04-film-recipes.mp3", "Lesson 4")}
<nav class="chips"><a href="#l4-save">How to save</a><a href="#l4-cy">☀️ Cyprus</a><a href="#l4-bp">🎄 Budapest</a><a href="#l4-tips">Tips</a></nav>

<h2 id="l4-save">Save a recipe into a slot (C1–C7)</h2>
<label class="chk"><input type="checkbox" data-k="r:auto"><span class="tick"></span><span class="ct"><b>First, once: AUTO UPDATE CUSTOM SETTING → DISABLE</b>
<small>MENU → IMAGE QUALITY SETTING → AUTO UPDATE CUSTOM SETTING</small><em>Otherwise any setting you change while shooting quietly rewrites the recipe.</em></span></label>
<ol class="steps">
<li>MENU → IMAGE QUALITY SETTING → <b>EDIT/SAVE CUSTOM SETTING</b>.</li>
<li>Pick the slot (for example <b>C1</b>) and press MENU/OK. For an empty slot choose <b>CREATE NEW</b>, OK.</li>
<li>Choose <b>EDIT/CHECK</b>. You get a list of settings.</li>
<li>Go down the list and set each line exactly as in the recipe card below. Press MENU/OK on an item, change it, MENU/OK again.</li>
<li><b>WHITE BALANCE:</b> pick the option (e.g. COLOR TEMPERATURE, then turn the rear dial to 5200K), press MENU/OK,
then move the focus stick until the screen reads the recipe's <b>R</b> and <b>B</b> numbers. MENU/OK.</li>
<li>Last: <b>EDIT CUSTOM NAME</b>, type the recipe name, SET. Tick "Saved" on the card.</li>
</ol>
<div class="box blue"><b>To use one:</b> press <b>Q</b> → SELECT CUSTOM SETTING → pick C1–C7. The name shows on screen.
To go back to your normal setup, choose NOTHING SELECTED.</div>

<h2 id="l4-cy">☀️ Cyprus: sea, villages, vineyards</h2>
{cy}
<h2 id="l4-bp">🎄 Budapest Christmas: markets, lights, blue hour</h2>
{bp}

<h2 id="l4-tips">Tips</h2>
<div class="box"><b>The exposure dial.</b> These recipes want +⅓ to +1, unlike Lesson 1. They're built with darker highlights,
so they can take it. Watch the histogram: if it piles up against the right edge, go back to 0.</div>
<ul class="steps">
<li><b>DR400 needs ISO 500+</b> and DR200 needs 250+. In bright sun the camera raises ISO by itself. That's fine.</li>
<li><b>Clarity</b> makes the camera pause about a second after each shot, and is switched off in burst mode. Normal.</li>
<li><b>Christmas markets at night:</b> aperture ring at <b>f/2</b>, ISO A, C6 (CineStill 800T). Put people in front of the stalls' lights.</li>
<li><b>Snow:</b> exposure dial <b>+⅔</b>, or the camera makes white snow grey.</li>
<li><b>Homework:</b> one day, one recipe, no switching. Then try a different one the next day and compare.</li>
</ul>
<p class="small">Recipes by Ritchie Roesch, Fuji X Weekly. All are for 5th-generation cameras, which includes the X100VI.</p>
</section>

<!-- SETUP -->
<section class="view" id="v-setup">
<div class="kick">Do once · about 20 minutes</div>
<h1>Camera setup</h1>
<p class="lead">Everything to change once, grouped the way the camera menu is. Press <b>MENU/OK</b> to open the menu,
move with the focus stick, press MENU/OK to choose. Ticks here and in Lesson 1 are shared.</p>
<div class="prog"><i id="pall"></i></div>
<div class="box"><b>Where is RAW?</b> MENU → IMAGE QUALITY SETTING → IMAGE QUALITY → <b>FINE+RAW</b>.
Faster: press <b>Q</b> and pick IMAGE QUALITY.</div>
{setup_html}
<p class="small">Menu names as printed in Fujifilm's X100VI owner's manual. If your camera shows something slightly different,
update the firmware: MENU → SET UP → USER SETTING → FIRMWARE UPGRADE shows the current version.</p>
</section>

<!-- SEND -->
<section class="view" id="v-send">
<div class="kick">After every shoot</div>
<h1>Photos and reviews</h1>
<h2>Full review (the main way)</h2>
<ol class="steps">
<li>Put the SD card in the <b>MacBook Pro</b>.</li>
<li>Wait for the <b>"Fuji import done"</b> notification. New photos go to <b>iCloud Drive › Fuji › Shoots › date</b>
and sync to your phone (Files app).</li>
<li>Eject the card. The photos stay on it until you format it in the camera.</li>
<li>Open a Claude session on the Pro and say: <b>"review my new Fuji photos"</b>. You get sorting, what works, what to fix,
retouched keepers and the next lesson.</li>
</ol>
<div class="box">Format the card in the camera only <b>after</b> you've seen "Fuji import done":
MENU → SET UP → USER SETTING → FORMAT.</div>
<h2>Questions any time</h2>
<p>Ask in any Claude session: "which recipe for tonight?", "how do I set the grid?", "why is this photo blurry?".
You can also drop a few photos straight into the chat for a quick look.</p>
<h2>How the review shapes the next lesson</h2>
<p>Every review is saved with the shoot (<b>_REVIEW.md</b>), your keepers get retouched, and your progress is tracked.
The next lesson starts from what the review found, with examples from your own photos.</p>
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
  const bar = (id, list) => document.getElementById(id).style.width = (100 * list.filter(x => x.checked).length / list.length) + '%';
  const uniq = sel => {{ const m = {{}}; boxes.filter(sel).forEach(x => m[x.dataset.k] = x); return Object.values(m); }};
  bar('pset', boxes.filter(x => x.dataset.l && x.dataset.k.startsWith('u:')));
  bar('phw', boxes.filter(x => x.dataset.k[0] === 'h'));
  const lb = boxes.filter(x => x.dataset.l); const done = lb.filter(x => x.checked).length;
  document.getElementById('l1pill').textContent = done === lb.length ? 'Done ✓' : done ? done + '/' + lb.length : 'Now';
  const all = uniq(x => x.dataset.k.startsWith('u:')); const d2 = all.filter(x => x.checked).length;
  bar('pall', all);
  const rs = uniq(x => x.dataset.r); document.getElementById('l4pill').textContent = rs.filter(x => x.checked).length === rs.length ? 'Done ✓' : rs.filter(x => x.checked).length + '/' + rs.length;
  document.getElementById('setpill').textContent = d2 === all.length ? 'Done ✓' : d2 + '/' + all.length;
}}
load(s => {{ state = s || {{}}; boxes.forEach(b => b.checked = !!state[b.dataset.k]); prog(); }});
boxes.forEach(b => b.addEventListener('change', () => {{
  state[b.dataset.k] = b.checked;
  boxes.forEach(o => {{ if (o.dataset.k === b.dataset.k) o.checked = b.checked; }});
  save(state); prog();
  if (tg && tg.HapticFeedback) tg.HapticFeedback.impactOccurred('light');
}}));
// ---- routing
function route() {{
  const h = location.hash.slice(1) || 'home';
  const v = h.startsWith('l1') ? 'l1' : h.startsWith('l4') ? 'l4' : (['send','setup'].includes(h) ? h : 'home');
  document.querySelectorAll('.view').forEach(x => x.classList.toggle('on', x.id === 'v-' + v));
  if (h.startsWith('l1-') || h.startsWith('l4-')) {{ const el = document.getElementById(h); if (el) el.scrollIntoView({{behavior:'smooth'}}); }}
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
