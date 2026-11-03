"""Pizza Panic touch-control asset generator.
Glossy candy bubbles with grey bevelled rims and chunky yellow outlined icons, matching the menus.
Builds SVG sources, then renders PNGs (normal + pressed) through headless Chromium."""
import os, math
from playwright.sync_api import sync_playwright

OUT = "/home/claude/pizzapanic_touch_ui"
SVG_DIR, PNG_DIR = f"{OUT}/svg", f"{OUT}/png"
os.makedirs(SVG_DIR, exist_ok=True); os.makedirs(PNG_DIR, exist_ok=True)

INK = "#2b1606"                                   # dark outline used on all lettering
YEL_HI, YEL, YEL_LO = "#fffbb0", "#fff04a", "#f2b400"
BODIES = {   # (highlight, mid, edge) sampled from the menu bubbles
    "green":  ("#c8f58a", "#5fc23a", "#1f6e14"),   # PLAY
    "orange": ("#ffb27a", "#f0662e", "#a8300c"),   # HELP
    "blue":   ("#7cc0ff", "#1f78e8", "#0a2f86"),   # OPTIONS / background
}

def darker(hexc, f):
    r, g, b = (int(hexc[i:i+2], 16) for i in (1, 3, 5))
    return "#%02x%02x%02x" % tuple(int(v * f) for v in (r, g, b))

def defs(color, pressed, body_opacity=1.0):
    hi, mid, lo = BODIES[color]
    if pressed:
        hi, mid, lo = darker(hi, .82), darker(mid, .82), darker(lo, .85)
    return f'''<defs>
  <radialGradient id="body" cx=".45" cy="{'.55' if pressed else '.35'}" r=".75">
    <stop offset="0" stop-color="{hi}" stop-opacity="{body_opacity}"/>
    <stop offset=".55" stop-color="{mid}" stop-opacity="{body_opacity}"/>
    <stop offset="1" stop-color="{lo}" stop-opacity="{min(1, body_opacity + .1)}"/>
  </radialGradient>
  <linearGradient id="rim" x1="0" y1="0" x2="0" y2="1">
    <stop offset="0" stop-color="{'#bdbdbd' if pressed else '#ffffff'}"/>
    <stop offset=".5" stop-color="#cfcfcf"/>
    <stop offset="1" stop-color="{'#ffffff' if pressed else '#8e8e8e'}"/>
  </linearGradient>
  <linearGradient id="gloss" x1="0" y1="0" x2="0" y2="1">
    <stop offset="0" stop-color="#ffffff" stop-opacity="{.35 if pressed else .75}"/>
    <stop offset="1" stop-color="#ffffff" stop-opacity="0"/>
  </linearGradient>
  <linearGradient id="yel" x1="0" y1="0" x2="0" y2="1">
    <stop offset="0" stop-color="{YEL_HI}"/><stop offset=".45" stop-color="{YEL}"/><stop offset="1" stop-color="{YEL_LO}"/>
  </linearGradient>
  <radialGradient id="inshadow" cx=".5" cy=".5" r=".5">
    <stop offset=".75" stop-color="#000" stop-opacity="0"/><stop offset="1" stop-color="#000" stop-opacity="{.45 if pressed else .2}"/>
  </radialGradient>
  <filter id="shadow" x="-30%" y="-30%" width="160%" height="160%"><feGaussianBlur stdDeviation="6"/></filter>
</defs>'''

def bubble(C, R, rim=11, pressed=False, gloss=True):
    sh = 4 if pressed else 9
    g = (f'<ellipse cx="{C}" cy="{C - R*.48:.1f}" rx="{R*.68:.1f}" ry="{R*.38:.1f}" fill="url(#gloss)"/>' if gloss else "")
    return f'''
  <circle cx="{C}" cy="{C+sh}" r="{R+rim}" fill="#000" opacity=".35" filter="url(#shadow)"/>
  <circle cx="{C}" cy="{C}" r="{R+rim}" fill="url(#rim)" stroke="{INK}" stroke-opacity=".55" stroke-width="3"/>
  <circle cx="{C}" cy="{C}" r="{R+1}" fill="#3a3a3a" opacity=".45"/>
  <circle cx="{C}" cy="{C}" r="{R}" fill="url(#body)"/>
  <circle cx="{C}" cy="{C}" r="{R}" fill="url(#inshadow)"/>
  {g}'''

def outlined(d, w=9):
    """Chunky yellow shape with a dark outline, like the menu lettering."""
    return f'<path d="{d}" fill="url(#yel)" stroke="{INK}" stroke-width="{w}" stroke-linejoin="round" paint-order="stroke"/>'

def wrap(S, pressed, inner):
    s = .95 if pressed else 1.0
    return f'<g transform="translate({S/2},{S/2}) scale({s}) translate({-S/2},{-S/2})">{inner}</g>'

# ---------------- icons (centred on 0,0) ----------------
def ico_jump():
    arrow = "M0,-58 L40,-14 L18,-14 L18,14 L-18,14 L-18,-14 L-40,-14 Z"
    deck = "M-46,30 L46,30 Q56,30 58,22 L62,22 Q60,42 46,42 L-46,42 Q-60,42 -62,22 L-58,22 Q-56,30 -46,30 Z"
    wheels = "".join(f'<circle cx="{x}" cy="50" r="8" fill="#e8e8e8" stroke="{INK}" stroke-width="5" paint-order="stroke"/>' for x in (-30, 30))
    deck_svg = f'<path d="{deck}" fill="#e2462a" stroke="{INK}" stroke-width="7" stroke-linejoin="round" paint-order="stroke"/>'
    return outlined(arrow) + wheels + deck_svg

def ico_pause():
    bar = lambda x: f"M{x},-34 Q{x},-40 {x+6},-40 L{x+18},-40 Q{x+24},-40 {x+24},-34 L{x+24},34 Q{x+24},40 {x+18},40 L{x+6},40 Q{x},40 {x},34 Z"
    return outlined(bar(-32)) + outlined(bar(8))

def ico_chevron():
    return outlined("M0,-26 L30,6 L14,6 L14,22 L-14,22 L-14,6 L-30,6 Z", 7)

# ---------------- assets ----------------
def button_svg(color, icon, pressed, S=256, R=96, icon_scale=1.0):
    C = S / 2
    dy = 3 if pressed else 0
    ico = f'<g transform="translate({C},{C+dy}) scale({icon_scale})">{icon}</g>'
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{S}" height="{S}" viewBox="0 0 {S} {S}">'
            f'{defs(color, pressed)}{wrap(S, pressed, bubble(C, R, pressed=pressed) + ico)}</svg>')

def analog_base_svg(pressed):
    S, R = 512, 196; C = S / 2
    # sunburst wedges like the menu background
    rays = ""
    for i in range(16):
        a0, a1 = math.radians(i * 22.5), math.radians(i * 22.5 + 11.25)
        rays += (f'<path d="M{C},{C} L{C+R*math.cos(a0):.1f},{C+R*math.sin(a0):.1f} '
                 f'A{R},{R} 0 0 1 {C+R*math.cos(a1):.1f},{C+R*math.sin(a1):.1f} Z" fill="#ffffff" opacity=".07"/>')
    chev = "".join(f'<g transform="translate({C},{C}) rotate({a}) translate(0,{-R+52}) scale(1.15)">{ico_chevron()}</g>'
                   for a in (0, 90, 180, 270))
    well = f'<circle cx="{C}" cy="{C}" r="{R*.42:.1f}" fill="#000" opacity=".18"/><circle cx="{C}" cy="{C}" r="{R*.42:.1f}" fill="none" stroke="#fff" stroke-opacity=".25" stroke-width="3"/>'
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{S}" height="{S}" viewBox="0 0 {S} {S}">'
            f'{defs("blue", pressed, body_opacity=.78)}{bubble(C, R, rim=16, pressed=pressed, gloss=False)}{rays}{well}'
            f'<ellipse cx="{C}" cy="{C-R*.55:.1f}" rx="{R*.6:.1f}" ry="{R*.28:.1f}" fill="url(#gloss)" opacity=".6"/>{chev}'
            + (f'<circle cx="{C}" cy="{C}" r="{R+8}" fill="none" stroke="{YEL}" stroke-width="7" opacity=".9"/>' if pressed else '')
            + '</svg>')

def analog_knob_svg(pressed):
    """Pepperoni-pizza thumbstick cap in a grey bevel ring."""
    S, R = 256, 86; C = S / 2
    pep = ""
    for (x, y) in ((-30, -24), (24, -34), (-4, 8), (36, 16), (-30, 30), (14, 44), (-6, -44)):
        pep += (f'<circle cx="{C+x}" cy="{C+y}" r="13" fill="#c42a1a" stroke="#7a1208" stroke-width="2.5"/>'
                f'<circle cx="{C+x-4}" cy="{C+y-4}" r="4" fill="#ff8a6a" opacity=".7"/>')
    greens = ""
    for (x, y, rot) in ((10, -22, 20), (-50, -2, 110), (52, -8, 70), (-20, 50, 160), (40, 46, 30), (-44, -48, 140), (52, -46, 90), (-14, -60, 10)):
        greens += (f'<path transform="translate({C+x},{C+y}) rotate({rot})" d="M-6,2 Q0,-6 6,2" fill="none" '
                   f'stroke="#2f9a2a" stroke-width="4.5" stroke-linecap="round"/>')
    dy = 2 if pressed else 0
    pizza = f'''<g transform="translate(0,{dy})">
  <circle cx="{C}" cy="{C}" r="{R-2}" fill="#d8922e" stroke="#7a4410" stroke-width="3"/>
  <circle cx="{C}" cy="{C}" r="{R-14}" fill="#d8401a"/>
  <path d="M{C-R+20},{C} Q{C-R+16},{C-40} {C-40},{C-R+22} Q{C},{C-R+14} {C+40},{C-R+20} Q{C+R-16},{C-38} {C+R-18},{C+4}
           Q{C+R-20},{C+44} {C+38},{C+R-22} Q{C},{C+R-16} {C-42},{C+R-22} Q{C-R+18},{C+40} {C-R+20},{C} Z" fill="#ffcf4a"/>
  {pep}{greens}
  <ellipse cx="{C}" cy="{C-R*.42:.1f}" rx="{R*.62:.1f}" ry="{R*.34:.1f}" fill="url(#gloss)"/>
</g>'''
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{S}" height="{S}" viewBox="0 0 {S} {S}">{defs("orange", pressed)}'
            f'{wrap(S, pressed, bubble(C, R, rim=12, pressed=pressed, gloss=False) + pizza)}</svg>')

ASSETS = {
    "btn_jump":    lambda p: button_svg("green", ico_jump(), p, icon_scale=1.05),
    "btn_pause":   lambda p: button_svg("orange", ico_pause(), p, S=160, R=56, icon_scale=.72),
    "analog_base": analog_base_svg,
    "analog_knob": analog_knob_svg,
}

if __name__ == "__main__":
    with sync_playwright() as pw:
        b = pw.chromium.launch(); page = b.new_page()
        for name, fn in ASSETS.items():
            for state in ("normal", "pressed"):
                svg = fn(state == "pressed"); base = f"{name}_{state}"
                open(f"{SVG_DIR}/{base}.svg", "w").write(svg)
                w = int(svg.split('width="')[1].split('"')[0])
                page.set_viewport_size({"width": w, "height": w})
                page.set_content(f"<html><body style='margin:0;background:transparent'>{svg}</body></html>")
                page.locator("svg").screenshot(path=f"{PNG_DIR}/{base}.png", omit_background=True)
        b.close()
    print("done")
