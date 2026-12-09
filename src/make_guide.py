"""Builds the X100VI Lesson 1 guide (HTML -> PDF via headless Chrome)."""
import os, subprocess

OR, BL, GR, INK = '#E8590C', '#1C7ED6', '#495057', '#212529'
BODY, BODY2, METAL = '#F1F3F5', '#DEE2E6', '#ADB5BD'

def callout(x, y, lx, ly, text, color=GR, sub=None, anchor=None):
    anchor = anchor or ('end' if lx < x else 'start')
    dx = -6 if anchor == 'end' else 6
    s = f'<circle cx="{x}" cy="{y}" r="4.5" fill="{color}"/>'
    s += f'<polyline points="{x},{y} {lx},{ly}" stroke="{color}" stroke-width="1.6" fill="none"/>'
    s += f'<text x="{lx+dx}" y="{ly+5}" text-anchor="{anchor}" class="lab" fill="{color}">{text}</text>'
    if sub:
        s += f'<text x="{lx+dx}" y="{ly+22}" text-anchor="{anchor}" class="sub">{sub}</text>'
    return s

def knurl_circle(cx, cy, r, fill=METAL, n=48):
    s = f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{fill}" stroke="{INK}" stroke-width="2"/>'
    import math
    for i in range(n):
        a = 2 * math.pi * i / n
        x1, y1 = cx + (r - 6) * math.cos(a), cy + (r - 6) * math.sin(a)
        x2, y2 = cx + r * math.cos(a), cy + r * math.sin(a)
        s += f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{INK}" stroke-width="1"/>'
    return s

# ---------------- TOP VIEW (looking down, back of camera toward you) ----------------
top = f'''<svg viewBox="-150 0 1330 520" xmlns="http://www.w3.org/2000/svg">
<text x="500" y="28" text-anchor="middle" class="cap">Looking down at the camera, lens pointing away from you</text>
<!-- lens -->
<rect x="420" y="95" width="150" height="38" fill="{METAL}" stroke="{INK}" stroke-width="2"/>
<rect x="415" y="133" width="160" height="34" fill="{BODY2}" stroke="{INK}" stroke-width="2"/>
<rect x="408" y="167" width="174" height="36" fill="{METAL}" stroke="{OR}" stroke-width="4"/>
{''.join(f'<line x1="{x}" y1="169" x2="{x}" y2="201" stroke="{INK}" stroke-width="1"/>' for x in range(414, 580, 8))}
<!-- body -->
<rect x="120" y="203" width="760" height="170" rx="22" fill="{BODY}" stroke="{INK}" stroke-width="2.5"/>
<rect x="160" y="373" width="110" height="22" rx="4" fill="{BODY2}" stroke="{INK}" stroke-width="2"/>
<rect x="175" y="203" width="90" height="12" fill="#CED4DA" stroke="{INK}" stroke-width="1.5"/>
<!-- hot shoe -->
<rect x="330" y="245" width="90" height="70" rx="4" fill="{BODY2}" stroke="{INK}" stroke-width="2"/>
<rect x="345" y="258" width="60" height="44" fill="none" stroke="{INK}" stroke-width="1.5"/>
<!-- shutter speed / ISO dial -->
{knurl_circle(620, 285, 62)}
<circle cx="620" cy="285" r="40" fill="{BODY}" stroke="{INK}" stroke-width="1.5"/>
<text x="620" y="281" text-anchor="middle" class="dialtxt">A · 250</text>
<text x="620" y="299" text-anchor="middle" class="dialtxt2">ISO window</text>
<circle cx="620" cy="285" r="64" fill="none" stroke="{OR}" stroke-width="4"/>
<!-- shutter button + on/off -->
<circle cx="735" cy="250" r="27" fill="{METAL}" stroke="{INK}" stroke-width="2"/>
<rect x="752" y="232" width="26" height="10" rx="3" fill="{METAL}" stroke="{INK}" stroke-width="1.5"/>
<circle cx="735" cy="250" r="16" fill="#E9ECEF" stroke="{INK}" stroke-width="2"/>
<!-- Fn1 -->
<circle cx="800" cy="236" r="10" fill="{BODY2}" stroke="{INK}" stroke-width="2"/>
<!-- exposure comp dial -->
{knurl_circle(815, 330, 44)}
<circle cx="815" cy="330" r="27" fill="{BODY}" stroke="{INK}" stroke-width="1.5"/>
<text x="815" y="336" text-anchor="middle" class="dialtxt">0</text>
<circle cx="815" cy="330" r="46" fill="none" stroke="{OR}" stroke-width="4"/>
<!-- strap lugs -->
<rect x="104" y="260" width="16" height="22" rx="4" fill="{METAL}" stroke="{INK}" stroke-width="1.5"/>
<rect x="880" y="260" width="16" height="22" rx="4" fill="{METAL}" stroke="{INK}" stroke-width="1.5"/>
<text x="500" y="470" text-anchor="middle" class="cap">↓ you are here (back of the camera, LCD screen side)</text>
{callout(495, 185, 300, 140, "① Aperture ring", OR, "on the lens, next to the body", 'end')}
{callout(495, 115, 300, 80, "Control / focus ring", GR, "front part of the lens", 'end')}
{callout(375, 280, 300, 430, "Hot shoe", GR, "for an external flash", 'end')}
{callout(215, 385, 110, 430, "Viewfinder (eyepiece)", GR, None, 'end')}
{callout(620, 223, 700, 75, "② Shutter speed dial", OR, "lift + turn = ③ ISO", 'start')}
{callout(735, 250, 835, 120, "Shutter button", BL, "half-press = focus", 'start')}
{callout(770, 236, 835, 175, "ON / OFF switch", BL, "collar around the button", 'start')}
{callout(800, 236, 900, 215, "Fn1", GR, None, 'start')}
{callout(815, 376, 860, 440, "④ Exposure compensation", OR, "brighter + / darker −", 'start')}
</svg>'''

# ---------------- FRONT VIEW ----------------
front = f'''<svg viewBox="-150 0 1330 560" xmlns="http://www.w3.org/2000/svg">
<text x="500" y="28" text-anchor="middle" class="cap">Facing the camera (as the person you photograph sees it)</text>
<rect x="140" y="110" width="720" height="350" rx="26" fill="{BODY}" stroke="{INK}" stroke-width="2.5"/>
<line x1="140" y1="200" x2="860" y2="200" stroke="{INK}" stroke-width="1"/>
<!-- top dials (mirrored) -->
<rect x="160" y="92" width="80" height="18" rx="4" fill="{METAL}" stroke="{INK}" stroke-width="1.5"/>
<rect x="320" y="86" width="130" height="24" rx="4" fill="{METAL}" stroke="{INK}" stroke-width="1.5"/>
<rect x="245" y="96" width="44" height="14" rx="3" fill="{METAL}" stroke="{INK}" stroke-width="1.5"/>
<rect x="545" y="98" width="100" height="12" fill="{BODY2}" stroke="{INK}" stroke-width="1.5"/>
<!-- viewfinder window -->
<rect x="700" y="135" width="120" height="70" rx="6" fill="#ADB5BD" stroke="{INK}" stroke-width="2"/>
<!-- flash + AF lamp -->
<rect x="560" y="140" width="60" height="18" rx="3" fill="#CED4DA" stroke="{INK}" stroke-width="1.5"/>
<circle cx="470" cy="150" r="8" fill="#FFD8A8" stroke="{INK}" stroke-width="1.5"/>
<!-- viewfinder lever with Fn2 -->
<path d="M 300 150 L 360 150" stroke="{INK}" stroke-width="9" stroke-linecap="round"/>
<circle cx="300" cy="150" r="17" fill="{METAL}" stroke="{INK}" stroke-width="2"/>
<circle cx="300" cy="150" r="9" fill="{BODY2}" stroke="{INK}" stroke-width="1.5"/>
<!-- front command dial -->
<rect x="165" y="140" width="70" height="20" rx="8" fill="{METAL}" stroke="{INK}" stroke-width="2"/>
{''.join(f'<line x1="{x}" y1="142" x2="{x}" y2="158" stroke="{INK}" stroke-width="1"/>' for x in range(172, 232, 6))}
<!-- lens -->
{knurl_circle(470, 315, 135, METAL, 90)}
<circle cx="470" cy="315" r="137" fill="none" stroke="{OR}" stroke-width="4"/>
<circle cx="470" cy="315" r="122" fill="{BODY2}" stroke="{INK}" stroke-width="2"/>
<circle cx="470" cy="315" r="104" fill="#CED4DA" stroke="{INK}" stroke-width="2"/>
<circle cx="470" cy="315" r="78" fill="#495057" stroke="{INK}" stroke-width="2"/>
<circle cx="450" cy="295" r="22" fill="#868E96" opacity=".6"/>
<!-- aperture numbers on ring -->

<!-- focus mode selector on side -->
<rect x="860" y="270" width="18" height="70" rx="5" fill="{METAL}" stroke="{INK}" stroke-width="2"/>
<rect x="862" y="290" width="14" height="22" rx="3" fill="{BL}"/>
<!-- strap lugs -->
<rect x="124" y="170" width="16" height="24" rx="4" fill="{METAL}" stroke="{INK}" stroke-width="1.5"/>
<rect x="860" y="170" width="16" height="24" rx="4" fill="{METAL}" stroke="{INK}" stroke-width="1.5"/>
{callout(340, 290, 120, 300, "① Aperture ring", OR, "ring closest to the body", 'end')}
{callout(375, 380, 120, 380, "Control / focus ring", GR, "middle ring", 'end')}
{callout(400, 400, 120, 460, "Front ring", GR, "unscrews: filter adapter here", 'end')}
{callout(200, 150, 120, 60, "Front command dial", GR, None, 'end')}
{callout(300, 150, 300, 520, "Fn2 button", GR, "centre of the lever", 'middle')}
{callout(355, 150, 120, 220, "Viewfinder lever", BL, "flip: optical ↔ electronic", 'end')}
{callout(470, 150, 560, 60, "AF-assist / self-timer lamp", GR, None, 'start')}
{callout(590, 149, 640, 520, "Flash", GR, None, 'start')}
{callout(760, 170, 880, 100, "Viewfinder window", GR, None, 'start')}
{callout(869, 301, 900, 400, "Focus mode switch", BL, "S · C · M  (Lesson 2)", 'start')}
</svg>'''

# ---------------- BACK VIEW ----------------
back = f'''<svg viewBox="-150 0 1330 560" xmlns="http://www.w3.org/2000/svg">
<text x="500" y="28" text-anchor="middle" class="cap">Back of the camera (what you see while shooting)</text>
<rect x="140" y="100" width="720" height="350" rx="26" fill="{BODY}" stroke="{INK}" stroke-width="2.5"/>
<!-- top dials peeking -->
<rect x="560" y="84" width="130" height="16" rx="4" fill="{METAL}" stroke="{INK}" stroke-width="1.5"/>
<rect x="760" y="88" width="80" height="12" rx="4" fill="{METAL}" stroke="{INK}" stroke-width="1.5"/>
<!-- eyepiece -->
<rect x="170" y="118" width="96" height="78" rx="10" fill="#495057" stroke="{INK}" stroke-width="2"/>
<rect x="188" y="134" width="60" height="46" rx="6" fill="#212529"/>
<rect x="150" y="135" width="12" height="40" rx="3" fill="{METAL}" stroke="{INK}" stroke-width="1.5"/>
<rect x="274" y="128" width="16" height="22" rx="3" fill="#343A40"/>
<!-- LCD -->
<rect x="165" y="212" width="440" height="220" rx="8" fill="#343A40" stroke="{INK}" stroke-width="2"/>
<text x="385" y="328" text-anchor="middle" class="lcd">LCD touch screen (tilts up/down)</text>
<!-- top row buttons -->
<circle cx="470" cy="148" r="13" fill="{BODY2}" stroke="{INK}" stroke-width="2"/>
<circle cx="535" cy="148" r="13" fill="{BODY2}" stroke="{INK}" stroke-width="2"/>
<!-- rear dial + lamp -->
<rect x="640" y="104" width="64" height="20" rx="8" fill="{METAL}" stroke="{INK}" stroke-width="2"/>
{''.join(f'<line x1="{x}" y1="106" x2="{x}" y2="122" stroke="{INK}" stroke-width="1"/>' for x in range(646, 700, 6))}
<circle cx="725" cy="125" r="5" fill="#51CF66" stroke="{INK}" stroke-width="1"/>
<!-- thumb rest + Q -->
<path d="M 750 140 Q 800 130 830 160 L 830 260 Q 800 240 760 250 Z" fill="{BODY2}" stroke="{INK}" stroke-width="1.5"/>
<circle cx="790" cy="170" r="13" fill="{BODY2}" stroke="{INK}" stroke-width="2"/>
<text x="790" y="175" text-anchor="middle" class="btn">Q</text>
<!-- right column -->
<circle cx="650" cy="232" r="15" fill="{METAL}" stroke="{INK}" stroke-width="2"/>
<circle cx="650" cy="232" r="6" fill="{INK}"/>
<circle cx="650" cy="282" r="14" fill="{BODY2}" stroke="{INK}" stroke-width="2"/>
<circle cx="650" cy="328" r="14" fill="{BODY2}" stroke="{INK}" stroke-width="2"/>
<text x="650" y="333" text-anchor="middle" class="btn">▶</text>
<circle cx="650" cy="374" r="14" fill="{BODY2}" stroke="{INK}" stroke-width="2"/>
<!-- connector door -->
<rect x="842" y="220" width="18" height="130" rx="4" fill="{BODY2}" stroke="{INK}" stroke-width="1.5"/>
{callout(156, 155, 110, 120, "Diopter wheel", GR, "sharpens the viewfinder for your eye", 'end')}
{callout(218, 157, 110, 200, "Viewfinder", GR, None, 'end')}
{callout(282, 139, 330, 200, "Eye sensor", GR, None, 'start')}
{callout(385, 380, 110, 420, "LCD screen", GR, None, 'end')}
{callout(470, 148, 420, 62, "DRIVE / DELETE", GR, "burst modes; bin in playback", 'end')}
{callout(535, 148, 560, 62, "AEL / AFL", GR, "locks exposure / focus", 'start')}
{callout(672, 114, 720, 40, "Rear command dial", GR, None, 'start')}
{callout(725, 125, 900, 108, "Indicator lamp", GR, None, 'start')}
{callout(790, 170, 900, 168, "Q quick menu", BL, "fastest way to change settings", 'start')}
{callout(650, 232, 900, 232, "Focus stick", BL, "move the focus point", 'start')}
{callout(650, 282, 900, 286, "MENU / OK", BL, None, 'start')}
{callout(650, 328, 900, 330, "PLAY (view photos)", GR, None, 'start')}
{callout(650, 374, 900, 374, "DISP / BACK", GR, "change screen info; Bluetooth", 'start')}
{callout(851, 330, 900, 430, "Ports: USB-C, HDMI, mic", GR, None, 'start')}
</svg>'''

def dial(title, svg_inner, now, why):
    return f'''<div class="dial"><svg viewBox="0 0 220 220">{svg_inner}</svg>
<h3>{title}</h3><p class="now">This week: <b>{now}</b></p><p>{why}</p></div>'''

import math
def ring_marks(labels, hi):
    s = knurl_circle(110, 110, 100, METAL, 60) + f'<circle cx="110" cy="110" r="78" fill="{BODY}" stroke="{INK}" stroke-width="1.5"/>'
    n = len(labels)
    for i, t in enumerate(labels):
        k = labels.index(hi)
        a = math.radians(-90 + 28 * (i - k))
        x, y = 110 + 56 * math.cos(a), 110 + 56 * math.sin(a)
        col = OR if t == hi else INK
        w = 800 if t == hi else 500
        s += f'<text x="{x:.1f}" y="{y+5:.1f}" text-anchor="middle" font-size="14" font-weight="{w}" fill="{col}">{t}</text>'
    s += f'<polygon points="110,4 103,16 117,16" fill="{OR}"/>'
    return s

dials = ''.join([
    dial('① Aperture ring (on the lens)', ring_marks(['2', '2.8', '4', '5.6', '8', '11', '16', 'A'], 'A'),
         'A (auto)', 'Small number (f/2) = blurry background, lets in lots of light. Big number (f/8) = everything sharp. Next week: try f/2.8.'),
    dial('② Shutter speed dial (top)', ring_marks(['T', '2', '15', '60', '250', '1000', '4000', 'A'], 'A'),
         'A (auto)', 'How long the shutter stays open. Fast (1/500) freezes kids and sport. Slow (1/30) blurs anything that moves.'),
    dial('③ ISO (lift the same dial)', ring_marks(['A', '125', '400', '800', '1600', '3200', '6400', 'H'], 'A'),
         'A (auto)', 'Pull the outer ring of the shutter dial UP and turn. Higher ISO = brighter in the dark, more grain. Auto is fine.'),
    dial('④ Exposure compensation (top right)', ring_marks(['−3', '−2', '−1', '0', '+1', '+2', '+3', 'C'], '0'),
         '0 (or −⅓ in bright sun)', 'Your dial was turned UP in 78% of your shots. That is why the skies came out white. Leave it at 0.'),
])

settings = [
    ('Exposure compensation dial', 'Set to 0', 'Top right dial'),
    ('Dynamic range', 'DR AUTO', 'MENU → Image Quality Setting → Dynamic Range'),
    ('Histogram on screen', 'ON', 'MENU → Screen Set-up → Display Custom Setting → Histogram'),
    ('Minimum shutter speed', '1/250, Max ISO 6400', 'MENU → Shooting Setting → ISO Auto Setting'),
    ('Face / eye detection', 'Face ON, Eye Auto', 'MENU → AF/MF Setting → Face/Eye Detection Setting'),
    ('Image quality', 'FINE + RAW', 'MENU → Image Quality Setting → Image Quality'),
    ('White balance', 'Auto White Priority', 'Q button → WB'),
    ('Grid + level', 'Grid 9 + Electronic Level', 'MENU → Screen Set-up → Display Custom Setting'),
    ('Lens hood', 'On, always', 'Needs the AR-X100 adapter ring'),
]
srows = ''.join(f'<tr><td class="ck">☐</td><td><b>{a}</b></td><td>{b}</td><td class="path">{c}</td></tr>' for a, b, c in settings)

html = f'''<!doctype html><html><head><meta charset="utf-8"><title>X100VI · Lesson 1</title>
<style>
@page {{ size: A4; margin: 14mm 14mm 16mm; }}
body {{ font-family: -apple-system, "Helvetica Neue", Arial, sans-serif; color: {INK}; font-size: 11.5pt; line-height: 1.45; }}
h1 {{ font-size: 26pt; margin: 0 0 4px; letter-spacing: -0.5px; }}
h2 {{ font-size: 17pt; margin: 0 0 6px; border-bottom: 3px solid {OR}; padding-bottom: 4px; }}
h3 {{ font-size: 12pt; margin: 6px 0 2px; }}
.page {{ page-break-after: always; }}
.page:last-child {{ page-break-after: auto; }}
.kicker {{ color: {OR}; font-weight: 700; text-transform: uppercase; letter-spacing: 1.5px; font-size: 9.5pt; }}
.lead {{ font-size: 12.5pt; color: #343A40; }}
svg {{ width: 100%; height: auto; display: block; }}
.lab {{ font-size: 17px; font-weight: 700; }}
.sub {{ font-size: 13.5px; fill: #495057; }}
.cap {{ font-size: 15px; fill: #868E96; font-style: italic; }}
.dialtxt {{ font-size: 15px; font-weight: 700; fill: {INK}; }}
.dialtxt2 {{ font-size: 11px; fill: #495057; }}
.ring {{ font-size: 13px; fill: {OR}; font-weight: 700; }}
.lcd {{ font-size: 17px; fill: #ADB5BD; }}
.btn {{ font-size: 13px; font-weight: 700; fill: {INK}; }}
.legend span {{ display: inline-block; margin-right: 16px; font-size: 10.5pt; }}
.sw {{ display: inline-block; width: 11px; height: 11px; border-radius: 50%; margin-right: 5px; vertical-align: -1px; }}
.dials {{ display: grid; grid-template-columns: 1fr 1fr; gap: 10px 22px; }}
.dial svg {{ width: 150px; margin: 0 auto; }}
.dial h3 {{ text-align: center; }}
.dial p {{ margin: 2px 0; font-size: 10.5pt; }}
.now {{ text-align: center; color: {OR}; }}
table {{ border-collapse: collapse; width: 100%; font-size: 10.5pt; }}
td, th {{ border-bottom: 1px solid #DEE2E6; padding: 4px 6px; vertical-align: top; text-align: left; }}
th {{ background: #F8F9FA; }}
.ck {{ width: 18px; font-size: 13pt; }}
.path {{ color: #495057; }}
.box {{ background: #FFF4E6; border-left: 4px solid {OR}; padding: 8px 12px; margin: 10px 0; }}
.blue {{ background: #E7F5FF; border-left-color: {BL}; }}
ol li, ul li {{ margin-bottom: 2px; }}
.small {{ font-size: 9.5pt; color: #868E96; }}
</style></head><body>

<div class="page">
<div class="kicker">Fujifilm X100VI · Lesson 1</div>
<h1>The four dials that control everything</h1>
<p class="lead">Your X100VI shows every important setting on a physical dial, so you don't need menus to take a good photo.
Learn where these four are and what they do, and you control the camera instead of it controlling you.</p>
<div class="legend"><span><i class="sw" style="background:{OR}"></i>Lesson 1: the four dials</span>
<span><i class="sw" style="background:{BL}"></i>Use every day</span><span><i class="sw" style="background:{GR}"></i>Good to know</span></div>
<h2>Top</h2>
{top}
<div class="box"><b>Full auto = aperture ring on A, shutter dial on A, ISO on A, exposure dial on 0.</b> Start every walk this week like that.</div>
</div>

<div class="page">
<h2>Front</h2>
{front}
<p class="small">The viewfinder lever switches between the <b>optical</b> finder (you see the real world through glass) and the
<b>electronic</b> one (you see exactly what the photo will look like). Beginners: use the electronic one. It shows you the brightness before you shoot.</p>
<h2>Back</h2>
{back}
</div>

<div class="page">
<h2>The four dials up close</h2>
<div class="dials">{dials}</div>
<div class="box blue"><b>Next step: aperture priority.</b> Once full auto feels easy, turn the lens ring from A to <b>f/2.8</b>.
Now you choose how blurry the background is and the camera does the rest. Most X100 photographers shoot like this every day.</div>
</div>

<div class="page">
<h2>Set these once (10 minutes, tonight)</h2>
<p>These fix the mistakes from your first 764 photos: white skies, blurry kids, crooked horizons and orange indoor shots.</p>
<table><tr><th></th><th>Setting</th><th>Set to</th><th>Where</th></tr>{srows}</table>
<h2 style="margin-top:18px">Homework: one 30-minute walk</h2>
<ol>
<li>Set the four dials to auto as on page 1, and do the settings above.</li>
<li>Photograph one subject (a flower, a chair, a person) at <b>f/2, f/4 and f/8</b>. At home, compare the backgrounds.</li>
<li>In bright sun, take the same shot with the exposure dial at <b>0</b>, then at <b>−⅔</b>. Look at the sky.</li>
<li>For every person: one shot as usual, then <b>two steps closer and crouched</b> to their eye level.</li>
<li>Put the photos in <b>iCloud Drive → Fuji → Inbox</b> and tell Claude "new photos". You'll get a review and the next lesson.</li>
</ol>
<div class="box"><b>Three habits worth more than any setting:</b> get two steps closer · get down to the kids' eye level · take 3 shots, then change something (angle, distance, vertical).</div>
<p class="small">Diagrams are simplified drawings for learning. The official numbered diagrams are in Fujifilm's X100VI manual:
fujifilm-dsc.com/en/manual/x100vi → Before You Begin → Parts of the Camera.<br>
Coming next: Lesson 2 · focus for moving kids · Lesson 3 · light · Lesson 4 · film simulations and your own recipe · Lesson 5 · composition · Lesson 6 · editing in Lightroom.</p>
</div>
</body></html>'''

here = os.path.dirname(os.path.abspath(__file__))
open(os.path.join(here, 'lesson1.html'), 'w').write(html)
print('html ok')
