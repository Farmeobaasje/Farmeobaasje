"""Draws the building on my profile page. Python standard library only.

    python build.py          draw everything
    python build.py --log    only redraw the site log from public GitHub data

Each floor is its own SVG, in a dark and a light version, for wide and narrow
screens. In the README the floors are stacked without a gap, so together they
form one building in which every floor is a link.
"""
import json
import os
import sys
import textwrap
import urllib.request
from datetime import datetime
from pathlib import Path
from xml.sax.saxutils import escape

USER = "Farmeobaasje"
OUT = Path(__file__).parent / "assets"

THEMES = {
    "dark": dict(ink="#7fb0ea", faint="#2f4f7a", room="#101a2b", text="#e6edf3", mute="#9fb0c3",
                 acc="#ff9447", ok="#5fd0a5", moon="#ffd479"),
    "light": dict(ink="#1d4f91", faint="#b4c9e3", room="#f3f7fc", text="#14202e", mute="#50617a",
                  acc="#c24c0a", ok="#1a7f5a", moon="#c98a00"),
}

CSS = """
text{font-family:-apple-system,BlinkMacSystemFont,'Segoe UI','Noto Sans',Helvetica,Arial,sans-serif;fill:%(text)s}
.m{font-family:ui-monospace,SFMono-Regular,'SF Mono',Menlo,Consolas,'Liberation Mono',monospace}
.mute{fill:%(mute)s}.fa{fill:%(acc)s}.fi{fill:%(ink)s}.fk{fill:%(ok)s}.fm{fill:%(moon)s}
.l{fill:none;stroke:%(ink)s;stroke-width:2;stroke-linecap:round;stroke-linejoin:round}
.thin{fill:none;stroke:%(faint)s;stroke-width:1.5;stroke-linecap:round}
.la{stroke:%(acc)s}.lk{stroke:%(ok)s}.room{fill:%(room)s}.slab{fill:%(ink)s}
.draw{stroke-dasharray:1;animation:draw 1.4s ease-out backwards}
@keyframes draw{from{stroke-dashoffset:1}to{stroke-dashoffset:0}}
"""
STILL = "@media (prefers-reduced-motion:reduce){*{animation:none!important}}"


def svg(name, theme, w, h, body, css=""):
    style = CSS % THEMES[theme] + css + STILL
    (OUT / f"{name}-{theme}.svg").write_text(
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}">'
        f"<style>{style}</style>{body}</svg>\n", encoding="utf-8", newline="\n")


def text(x, y, s, size, cls="", extra=""):
    return f'<text x="{x}" y="{y}" font-size="{size}" class="{cls}" {extra}>{escape(s)}</text>'


def line(d, cls="l", delay=0):
    return f'<path d="{d}" pathLength="1" class="{cls} draw" style="animation-delay:{delay}s"/>'


# ---- What happens in each room. Every drawing fits in 250 x 175. ----

def pocketfold():
    """A half-folded phone. The jump and the A button share one clock."""
    css = """
.run{animation:run 2.6s linear infinite}@keyframes run{from{transform:translateX(75px)}to{transform:translateX(-75px)}}
.hop{animation:hop 2.6s infinite}@keyframes hop{0%,46%,78%,100%{transform:none}62%{transform:translateY(-27px)}}
.press{animation:press 2.6s infinite}@keyframes press{0%,42%,60%,100%{fill-opacity:.25}46%,56%{fill-opacity:1}}
.bob{animation:bob 1.3s ease-in-out infinite alternate}@keyframes bob{to{transform:translateY(-4px)}}
"""
    body = """
<clipPath id="s"><rect x="60" y="13" width="130" height="66" rx="3"/></clipPath>
<rect x="50" y="4" width="150" height="166" rx="13" class="l"/>
<path d="M50 87H200" class="l"/><path d="M50 83h9v8h-9zM191 83h9v8h-9z" class="fi"/>
<rect x="60" y="13" width="130" height="66" rx="3" class="thin"/>
<g clip-path="url(#s)">
 <path d="M60 69H190" class="l"/>
 <path d="M150 30h4v-4h4v4h4v4h-4v4h-4v-4h-4z" class="fm bob"/>
 <g class="run"><path d="M118 57h14v12h-14z" class="fa"/></g>
 <g class="hop"><path d="M84 49h10v4h3v6h-3v3h3v6h-4v-4h-5v4h-4v-6h-3v-6h3z" class="fk"/></g>
</g>
<path d="M82 113h12v10h10v12h-10v10h-12v-10h-10v-12h10z" class="l"/>
<circle cx="174" cy="118" r="10" class="l"/><circle cx="174" cy="118" r="7" class="fa press" fill-opacity=".25"/>
<circle cx="150" cy="136" r="10" class="l"/>
<path d="M108 158h14M130 158h14" class="l"/>"""
    return body, css


def nightshift():
    """Every round: build, tests, browser. A tick only after the check."""
    css = "".join(
        f".t{i}{{animation:t{i} 7s infinite}}@keyframes t{i}{{0%,{p}%{{opacity:0}}{p + 2}%,94%{{opacity:1}}100%{{opacity:0}}}}"
        for i, p in enumerate((14, 34, 54, 68)))
    css += ".tw{animation:tw 2.4s ease-in-out infinite alternate}@keyframes tw{to{opacity:.2}}"
    rows = "".join(
        text(104, 56 + i * 20, w, 13, "m mute") + f'<path d="M196 {51 + i * 20}l5 5 9-10" class="l lk t{i}"/>'
        for i, w in enumerate(("build", "tests", "browser")))
    body = f"""
<rect x="6" y="14" width="68" height="84" rx="3" class="l"/>
<path d="M46 30a17 17 0 1 0 14 27a14 14 0 0 1-14-27z" class="fm"/>
<circle cx="20" cy="30" r="2" class="fm tw"/><circle cx="62" cy="78" r="2" class="fm tw" style="animation-delay:-1s"/>
<circle cx="22" cy="82" r="1.6" class="fm tw" style="animation-delay:-2s"/>
<rect x="90" y="28" width="152" height="98" rx="7" class="l"/>
<path d="M156 126v22M178 126v22M136 148h62" class="l"/><path d="M6 164H244" class="l"/>
{rows}<g class="t3">{text(104, 116, "round passed", 13, "m fk")}</g>
<path d="M22 164v-22h22v22M44 147h8v10h-8" class="l"/>"""
    return body, css


def bestek():
    """A question goes in, a specification comes out."""
    css = """
.w{stroke-dasharray:1;animation:w 6s infinite}@keyframes w{0%,8%{stroke-dashoffset:1}38%,92%{stroke-dashoffset:0;opacity:1}100%{stroke-dashoffset:0;opacity:0}}
.dot{animation:dot 1.2s infinite}@keyframes dot{0%,60%,100%{transform:none}30%{transform:translateY(-5px)}}
"""
    dots = "".join(f'<circle cx="{30 + i * 16}" cy="48" r="4" class="fa dot" style="animation-delay:{i * .15}s"/>' for i in range(3))
    marks = "".join(
        f'<path d="M136 {46 + i * 17}H{e}" pathLength="1" class="l w" style="animation-delay:{i * .5}s"/>'
        for i, e in enumerate((214, 198, 220, 190)))
    body = f"""
<path d="M12 24h68a6 6 0 0 1 6 6v36a6 6 0 0 1-6 6H40l-14 14V72H12a6 6 0 0 1-6-6V30a6 6 0 0 1 6-6z" class="l"/>{dots}
<path d="M92 104h16M102 98l7 6-7 6" class="l la"/>
<path d="M122 6h88l24 24v138H122z" class="l"/><path d="M210 6v24h24" class="l"/>
{marks}{text(136, 30, "SPEC", 13, "m fa", 'font-weight="700"')}
<path d="M140 156v-30l20-14 20 14v30zM180 134h38v22h-38M154 156v-14h12v14M194 134v22" pathLength="1" class="l la w" style="animation-delay:2s"/>"""
    return body, css


def kittenhats():
    """One big button on a chip, with nothing in between."""
    css = ".p{stroke-dasharray:10 90;animation:p 2.4s linear infinite}@keyframes p{from{stroke-dashoffset:100}to{stroke-dashoffset:0}}"
    traces = ["M84 70H52V40H14", "M84 90H12", "M84 110H52V142H14", "M166 70H198V40H236", "M166 90H238",
              "M166 110H198V142H236", "M108 132V166", "M125 132V170", "M142 132V166"]
    body = "".join(f'<path d="{t}" class="thin"/>' for t in traces)
    body += "".join(f'<path d="{t}" pathLength="100" class="l la p" style="animation-delay:{-i * .37:.2f}s"/>' for i, t in enumerate(traces))
    body += "".join(f'<circle cx="{x}" cy="{y}" r="4" class="fi"/>' for x, y in
                    ((14, 40), (12, 90), (14, 142), (236, 40), (238, 90), (236, 142)))
    body += """
<path d="M84 54V20l24 24h34l24-24v104a8 8 0 0 1-8 8H92a8 8 0 0 1-8-8z" class="l room" style="stroke-width:2.5"/>
<path d="M112 66l34 21-34 21z" class="fa"/>"""
    return body, css


FLOORS = [
    ("pocketfold", "PocketFold", "3", "the browser", pocketfold,
     "Nine handhelds and consoles in one browser tab, with controls that line up with the fold.",
     "JavaScript · WebAssembly · no framework"),
    ("nightshift", "NightShift", "2", "the night shift", nightshift,
     "A local AI model builds your project. Every round is checked with real builds, tests and a browser.",
     "Python · React · Docker · Ollama"),
    ("bestek", "Bestek", "1", "the drawing office", bestek,
     "Interviews you about your idea and writes the spec that your AI coding tools build from.",
     "TypeScript · React · local-first"),
    ("kittenhats", "KittenHATS", "0", "the bare metal", kittenhats,
     "A child-friendly start screen for a modified Switch. It runs before the firmware, with no OS underneath.",
     "C99 · Tegra X1 · 127,625 bytes"),
]


def floor(theme, wide, key, title, level, place, art, about, tech):
    body, css = art()
    delay = int(level) * .3  # built from the ground up
    ground = level == "0"
    label = f"FLOOR {level} · {place.upper()}" if not ground else f"FOUNDATION · {place.upper()}"
    if wide:
        w, h, left, right, tx, ty = 880, 200, 70, 850, 366, 46
        place_art = "translate(82 9)"
        lines = textwrap.wrap(about, 54)
    else:
        w, h, left, right, tx, ty = 440, 384, 8, 432, 28, 226
        place_art = "translate(95 12)"
        lines = textwrap.wrap(about, 46)
    out = f'<rect x="{left}" y="0" width="{right - left}" height="{h}" class="room"/>'
    if wide:
        out += f'<path d="M346 0V{h - 8}" class="thin"/>'
        if ground:
            out += "".join(f'<path d="M{x} {y + 16}l16-16" class="thin"/>'
                           for x in (4, 24, 44, 858) for y in range(4, h - 10, 24))
            out += f'<path d="M0 1H{left}M{right} 1H{w}" class="l"/>'
        else:
            out += f'<path d="M30 0V{h}M22 {h - 1}H38" class="thin"/>'
            out += f'<circle cx="30" cy="{h // 2}" r="15" class="l room" style="stroke-width:1.5"/>'
            out += text(30, h // 2 + 5, level, 15, "m", 'text-anchor="middle"')
    out += line(f"M{left} {h}V0", delay=delay) + line(f"M{right} {h}V0", delay=delay)
    out += f'<rect x="{left}" y="{h - 8}" width="{right - left}" height="8" class="slab"/>'
    out += f'<g transform="{place_art}">{body}</g>'
    out += text(tx, ty - 6, label, 13, "m fa")
    out += text(tx, ty + 28, title, 30, "", 'font-weight="700"')
    for i, s in enumerate(lines):
        out += text(tx, ty + 58 + i * 23, s, 17)
    out += text(tx, h - 24, tech, 14, "m mute")
    svg(f"{key}{'' if wide else '-small'}", theme, w, h, out, css)


def hero(theme, wide):
    css = """
.lift{animation:lift 5s ease-in-out infinite alternate}@keyframes lift{from{transform:translateY(-34px)}to{transform:none}}
"""
    if wide:
        w, h = 880, 300
        out = text(50, 50, "ALMERE, THE NETHERLANDS", 14, "m mute")
        out += text(48, 104, "Terry van den Ende", 46, "", 'font-weight="700"')
        out += text(50, 146, "I used to build with my hands.", 23)
        out += text(50, 178, "Now I build with code.", 23, "fa", 'font-weight="700"')
        # Tower crane, hoisting a block of code
        out += line("M762 276V40M784 280V40M762 40l22 24-22 24 22 24-22 24 22 24-22 24 22 24-22 24 22 24", delay=.4)
        out += line("M540 40H846M540 40l233-26 73 26M560 40V52H846V40M773 14V40", delay=.6)
        out += '<path d="M816 52h26v26h-26z" class="slab"/>'
        out += ('<clipPath id="c"><rect x="500" y="52" width="160" height="220"/></clipPath><g clip-path="url(#c)"><g class="lift">'
                '<path d="M600 0V120M600 120l-34 22M600 120l34 22" class="l"/>'
                '<rect x="562" y="142" width="76" height="46" rx="4" class="l la room"/>'
                + text(600, 173, "</>", 24, "m fa", 'text-anchor="middle" font-weight="700"') + "</g></g>")
        a, b, top, mid = 44, 876, 226, 460
    else:
        w, h = 440, 290
        out = text(20, 32, "ALMERE, THE NETHERLANDS", 14, "m mute")
        out += text(19, 78, "Terry van den Ende", 38, "", 'font-weight="700"')
        out += text(20, 116, "I used to build with my hands.", 22)
        out += text(20, 146, "Now I build with code.", 22, "fa", 'font-weight="700"')
        a, b, top, mid = 2, 438, 190, 220
    out += f'<path d="M{a} {h}L{mid} {top}L{b} {h}z" class="room"/>'
    out += line(f"M{a} {h - 2}L{mid} {top}L{b} {h - 2}", delay=1)
    out += f'<path d="M{a} {h - 4}H{b}v4H{a}z" class="slab"/>'
    out += f'<circle cx="{mid}" cy="{h - 34}" r="17" class="l"/><path d="M{mid} {h - 51}v34M{mid - 17} {h - 34}h34" class="l"/>'
    svg(f"hero{'' if wide else '-small'}", theme, w, h, out, css)


# ---- The site log: public repositories only ----

def api(path):
    req = urllib.request.Request("https://api.github.com/" + path, headers={"Accept": "application/vnd.github+json", "User-Agent": "profile-build"})
    if token := os.environ.get("GITHUB_TOKEN"):
        req.add_header("Authorization", "Bearer " + token)
    with urllib.request.urlopen(req, timeout=30) as r:
        return json.load(r)


def site_data():
    repos = [r for r in api(f"users/{USER}/repos?per_page=100&sort=pushed")
             if not (r["private"] or r["fork"] or r["name"] == USER)]
    commits, langs = [], {}
    for r in repos:
        for name, size in api(f"repos/{USER}/{r['name']}/languages").items():
            langs[name] = langs.get(name, 0) + size
    for r in repos[:5]:
        mine = [c for c in api(f"repos/{USER}/{r['name']}/commits?per_page=10") if len(c["parents"]) < 2]
        commits += [(c["commit"]["committer"]["date"], r["name"], c["commit"]["message"].splitlines()[0]) for c in mine[:2]]
    return sorted(commits, reverse=True)[:5], sorted(langs.items(), key=lambda x: -x[1])


def short(s, n):
    return s if len(s) <= n else s[:n - 1].rstrip(" ,.;:") + "…"


def log(theme, wide, commits, langs):
    w = 880 if wide else 440
    pad = 24 if wide else 16
    out = text(pad, 40, "SITE LOG", 14, "m fa", 'font-weight="700"')
    y = 72
    for when, repo, msg in commits:
        day = f"{datetime.fromisoformat(when.replace('Z', '+00:00')):%d %b %Y}"
        if wide:
            out += text(pad, y, day, 14, "m mute") + text(148, y, short(repo, 16), 15, "", 'font-weight="700"')
            out += text(280, y, short(msg, 70), 15)
            y += 30
        else:
            out += text(pad, y, repo, 16, "", 'font-weight="700"') + text(w - pad, y, day, 14, "m mute", 'text-anchor="end"')
            out += text(pad, y + 21, short(msg, 48), 15)
            y += 52
    y += 14
    out += f'<path d="M{pad} {y - 18}H{w - pad}" class="thin"/>'
    out += text(pad, y + 12, "MATERIALS" if not wide else "MATERIALS · code in my public repositories", 14, "m fa", 'font-weight="700"')
    y += 28
    total = sum(n for _, n in langs)
    shown = langs[:5]
    shown.append(("Other", total - sum(n for _, n in shown)))
    shades = ("acc", "ink", "ok", "moon", "mute", "faint")
    x, span = pad, w - 2 * pad
    cols = 6 if wide else 3
    for i, (name, n) in enumerate(shown):
        c, part = THEMES[theme][shades[i]], n / total
        out += f'<rect x="{x:.1f}" y="{y}" width="{max(span * part - 2, 1):.1f}" height="14" fill="{c}"/>'
        x += span * part
        lx, ly = pad + (i % cols) * span / cols, y + 42 + (i // cols) * 26
        out += f'<rect x="{lx:.0f}" y="{ly - 10}" width="10" height="10" fill="{c}"/>'
        out += text(round(lx + 16), ly, f"{name} {part:.0%}", 14)
    h = y + (66 if wide else 88)
    out = f'<rect x="1" y="9" width="{w - 2}" height="{h - 10}" class="l room"/>' + out
    svg(f"log{'' if wide else '-small'}", theme, w, h, out)


if __name__ == "__main__":
    OUT.mkdir(exist_ok=True)
    commits, langs = site_data()
    for theme in THEMES:
        for wide in (True, False):
            log(theme, wide, commits, langs)
            if "--log" not in sys.argv:
                hero(theme, wide)
                for f in FLOORS:
                    floor(theme, wide, *f)
