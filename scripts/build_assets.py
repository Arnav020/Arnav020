#!/usr/bin/env python3
"""Builds every graphic on the profile: light/dark x desktop/phone SVGs.

    pip install fonttools brotli
    npm i @fontsource/bricolage-grotesque @fontsource/ibm-plex-sans
    FONT_DIR=node_modules/@fontsource python scripts/build_assets.py

Fonts are subset and embedded, because GitHub serves README images in a sandbox
that cannot fetch anything external. Numbers come from each project's README.
"""
import base64, io, os
from pathlib import Path
from xml.sax.saxutils import escape

from fontTools import subset
from fontTools.ttLib import TTFont

FONT_DIR = Path(os.environ.get("FONT_DIR", "node_modules/@fontsource"))
OUT = Path(__file__).resolve().parent.parent / "assets"
FACES = {
    "d8": "bricolage-grotesque/files/bricolage-grotesque-latin-800-normal.woff2",
    "d6": "bricolage-grotesque/files/bricolage-grotesque-latin-600-normal.woff2",
    "b4": "ibm-plex-sans/files/ibm-plex-sans-latin-400-normal.woff2",
    "b6": "ibm-plex-sans/files/ibm-plex-sans-latin-600-normal.woff2",
}
THEMES = {
    "light": dict(bg="#F3F6F9", line="#D3DCE6", ink="#12233B", mute="#506178",
                  ok="#0B7A6E", hold="#A85F00", track="#DDE5EE"),
    "dark": dict(bg="#101B2B", line="#2A3A52", ink="#EAF0F7", mute="#9DAFC6",
                 ok="#4FCDB9", hold="#F2B04A", track="#22324A"),
}
_fonts = {k: TTFont(FONT_DIR / v) for k, v in FACES.items()}


def width(s, face, size, track=0.0):
    f = _fonts[face]
    cmap, hm, upm = f.getBestCmap(), f["hmtx"], f["head"].unitsPerEm
    missing = [c for c in s if ord(c) not in cmap]
    assert not missing, f"{face} lacks {missing!r} in {s!r}"
    return sum(hm[cmap[ord(c)]][0] for c in s) * size / upm + track * size * len(s)


class Svg:
    def __init__(self, w, h, theme):
        self.w, self.h, self.c = w, h, THEMES[theme]
        self.body, self.used, self.css = [], {}, []
        self.rect(1, 1, w - 2, h - 2, "bg", rx=18, stroke="line")

    def col(self, name):
        return self.c.get(name, name)

    def rect(self, x, y, w, h, fill="none", rx=0, stroke=None, sw=2, extra=""):
        s = f' stroke="{self.col(stroke)}" stroke-width="{sw}"' if stroke else ""
        self.body.append(f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" '
                         f'rx="{rx}" fill="{self.col(fill)}"{s} {extra}/>')

    def circle(self, x, y, r, fill, extra=""):
        self.body.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{self.col(fill)}" {extra}/>')

    def path(self, d, stroke, sw=2, extra="", fill="none"):
        self.body.append(f'<path d="{d}" fill="{self.col(fill)}" stroke="{self.col(stroke)}" '
                         f'stroke-width="{sw}" stroke-linecap="round" stroke-linejoin="round" {extra}/>')

    def text(self, x, y, s, face="b4", size=20, fill="ink", anchor="start", track=0.0, extra="", max_w=None):
        w = width(s, face, size, track)
        limit = max_w or self.w
        left = x - {"start": 0, "middle": w / 2, "end": w}[anchor]
        assert left >= 0 and left + min(w, limit) <= self.w + 0.5 and w <= limit + 0.5, \
            f"text overflows ({w:.0f}px > {limit:.0f}px): {s!r}"
        self.used.setdefault(face, set()).update(s)
        ls = f' letter-spacing="{track * size:.2f}"' if track else ""
        self.body.append(f'<text x="{x:.1f}" y="{y:.1f}" class="{face}" font-size="{size}" '
                         f'fill="{self.col(fill)}" text-anchor="{anchor}"{ls} {extra}>{escape(s)}</text>')

    def lines(self, x, y, items, lh, **kw):
        for i, s in enumerate(items):
            self.text(x, y + i * lh, s, **kw)

    def save(self, name, label):
        faces = []
        for face, chars in self.used.items():
            font = TTFont(FONT_DIR / FACES[face])
            sub = subset.Subsetter()
            sub.populate(text="".join(sorted(chars)))
            sub.subset(font)
            font.flavor = "woff2"
            buf = io.BytesIO()
            font.save(buf)
            data = base64.b64encode(buf.getvalue()).decode()
            faces.append(f'@font-face{{font-family:{face};src:url(data:font/woff2;base64,{data})}}'
                         f'.{face}{{font-family:{face},system-ui,sans-serif}}')
        motion = ""
        if self.css:
            motion = "@media (prefers-reduced-motion:no-preference){" + "".join(self.css) + "}"
        OUT.mkdir(exist_ok=True)
        (OUT / name).write_text(
            f'<svg xmlns="http://www.w3.org/2000/svg" width="{self.w}" height="{self.h}" '
            f'viewBox="0 0 {self.w} {self.h}" role="img" aria-label="{escape(label)}">'
            f'<style>{"".join(faces)}{motion}</style>{"".join(self.body)}</svg>\n')


# ---------------------------------------------------------------- hero
CASES = [
    ("A heart patient's test results", "Risk, with exact reasons", True),
    ("A question the docs do not cover", "Declines to answer", False),
    ("A bank SMS with one figure edited", "Marks the changed word", False),
    ("A fault the help article solves", "Steps quoted from it", True),
]
THESIS = "I build AI systems that show their evidence, and say so when they have none."


def hero(theme, phone):
    s = Svg(720, 900, theme) if phone else Svg(1200, 470, theme)
    s.css.append(
        ".wire{stroke-dasharray:1;stroke-dashoffset:1;animation:draw .7s ease-out forwards}"
        "@keyframes draw{to{stroke-dashoffset:0}}"
        ".out{opacity:0;animation:show .45s ease-out forwards}@keyframes show{to{opacity:1}}")
    if phone:
        s.text(44, 112, "Arnav Joshi", "d8", 92, track=-0.025)
        s.lines(46, 176, ["I build AI systems that show their", "evidence, and say so when",
                          "they have none."], 46, face="d6", size=36)
        s.text(46, 322, "AI / ML engineer. Agents, retrieval, backend.", "b4", 26, "mute")
        y0, step = 372, 126
    else:
        s.text(56, 138, "Arnav Joshi", "d8", 92, track=-0.025)
        s.lines(58, 212, ["I build AI systems that", "show their evidence,", "and say so when",
                          "they have none."], 46, face="d6", size=36)
        s.text(58, 424, "AI / ML engineer. Agents, retrieval, backend.", "b4", 20, "mute")
        y0, step = 58, 96
    for i, (claim, result, answered) in enumerate(CASES):
        tone = "ok" if answered else "hold"
        delay = 0.25 + i * 0.45
        y = y0 + i * step
        if phone:
            s.text(78, y + 30, claim, "b4", 27)
            s.path(f"M54 {y + 8} V{y + 68} H74", tone, 3, f'class="wire" pathLength="1" style="animation-delay:{delay}s"')
            s.body.append(f'<g class="out" style="animation-delay:{delay + .55}s">')
            s.circle(91, y + 68, 7, tone)
            s.text(110, y + 77, result, "b6", 27, tone)
            s.body.append("</g>")
        else:
            x, mid = 540, y + 34
            s.rect(x, y + 6, 330, 56, rx=10, stroke="line")
            s.text(x + 18, mid + 6, claim, "b4", 17, max_w=300)
            s.path(f"M{x + 330} {mid} H{x + 378}", tone, 2.5, f'class="wire" pathLength="1" style="animation-delay:{delay}s"')
            s.body.append(f'<g class="out" style="animation-delay:{delay + .55}s">')
            s.circle(x + 386, mid, 7, tone)
            s.text(x + 406, mid + 6, result, "b6", 18, tone)
            s.body.append("</g>")
    s.save(f"hero-{'phone' if phone else 'wide'}-{theme}.svg",
           f"Arnav Joshi. {THESIS}")


# ---------------------------------------------------------------- project cards
def chart_bars(s, x, y, w):
    """TapTrace: exact deeplinks on a 37-case, 5-domain benchmark."""
    s.text(x, y + 18, "Exact deeplinks, 37-case benchmark", "b6", 18)
    for i, (name, v) in enumerate([("TapTrace", 100), ("LLM only", 81), ("Rules only", 59), ("Hybrid", 46)]):
        yy = y + 46 + i * 38
        s.text(x, yy + 14, name, "b6" if i == 0 else "b4", 17, "ink" if i == 0 else "mute")
        bw = w - 170
        s.rect(x + 112, yy, bw, 18, "track", rx=4)
        s.rect(x + 112, yy, bw * v / 100, 18, "ok" if i == 0 else "mute", rx=4)
        s.text(x + w, yy + 15, f"{v}%", "b6", 17, "ok" if i == 0 else "mute", "end")


def chart_sources(s, x, y, w):
    """AnxiAway: three sources kept apart."""
    s.text(x, y + 18, "Three sources, never merged into a score", "b6", 18)
    cw = (w - 24) / 3
    for i, (a, b) in enumerate([("What you", "reported"), ("What your", "body showed"), ("What the", "model says")]):
        cx = x + i * (cw + 12)
        s.rect(cx, y + 40, cw, 66, rx=10, stroke="line")
        s.lines(cx + cw / 2, y + 68, [a, b], 22, face="b4", size=17, anchor="middle")
        s.path(f"M{cx + cw / 2} {y + 106} V{y + 126}", "ok", 2.5)
    s.rect(x, y + 126, w, 58, "track", rx=10)
    s.text(x + w / 2, y + 152, "Care agent picks the next step", "b6", 17, "ink", "middle")
    s.text(x + w / 2, y + 174, "only among those fixed safety code allows", "b4", 16, "mute", "middle")


def chart_lanes(s, x, y, w):
    """Pramaan: fusion rule."""
    s.text(x, y + 18, "A red flag needs strong evidence in 2 lanes", "b6", 18)
    for i, (lane, q, on) in enumerate([("Who", "is the sender real?", True), ("Changed", "was footage re-voiced?", True),
                                       ("What", "is it asking you to do?", False)]):
        yy = y + 42 + i * 50
        s.text(x, yy + 24, lane, "b6", 17)
        s.rect(x + 92, yy, w - 148, 36, rx=8, stroke="hold" if on else "line")
        s.text(x + 108, yy + 24, q, "b4", 17, "ink" if on else "mute")
        s.circle(x + w - 20, yy + 18, 10, "hold" if on else "track")


def chart_auc(s, x, y, w):
    """AngioLens: ROC-AUC with 95% CI, n = 303, 10x5 repeated nested CV."""
    s.text(x, y + 18, "ROC-AUC with 95% interval, n = 303", "b6", 18)
    lo, hi = 0.5, 1.0
    x0, x1 = x + 66, x + w - 62
    px = lambda v: x0 + (v - lo) / (hi - lo) * (x1 - x0)
    for i, (name, v, a, b) in enumerate([("CAD", .927, .89, .96), ("LAD", .842, .80, .88),
                                         ("LCX", .737, .68, .79), ("RCA", .712, .64, .78)]):
        yy = y + 52 + i * 32
        s.text(x, yy + 6, name, "b4", 17, "mute")
        s.path(f"M{x0} {yy} H{x1}", "track", 2)
        s.path(f"M{px(a):.1f} {yy} H{px(b):.1f}", "ok", 8, 'opacity="0.38"')
        s.circle(px(v), yy, 7, "ok")
        s.text(x + w, yy + 6, f"{v:.3f}", "b6", 17, "ink", "end")
    s.text(x0, y + 188, "0.5 = chance", "b4", 15, "mute")
    s.text(x1, y + 188, "1.0", "b4", 15, "mute", "end")


def chart_refusals(s, x, y, w):
    """Sentinel-RAG: 28 unanswerable questions (10 off-domain + 18 uncovered)."""
    s.text(x, y + 18, "28 questions its corpus cannot answer", "b6", 18)
    gap = (w - 24) / 13
    for i in range(28):
        s.circle(x + 12 + (i % 14) * gap, y + 56 + (i // 14) * 36, 11, "hold")
    s.text(x, y + 146, "28 refused, 0 answers made up", "b6", 22, "hold")
    s.text(x, y + 174, "95% interval for fabrication: 0 to 12.1%", "b4", 16, "mute")


def chart_faults(s, x, y, w):
    """Failure Injection Engine: the five endpoints."""
    s.text(x, y + 18, "Five endpoints, each failing its own way", "b6", 18)
    rows = [("/health", "baseline"), ("/fail/latency", "slow"), ("/fail/error", "503"),
            ("/fail/timeout", "504"), ("/fail/flaky", "500")]
    for i, (ep, what) in enumerate(rows):
        yy = y + 48 + i * 31
        tone = "ok" if i == 0 else "hold"
        s.text(x, yy + 5, ep, "b4", 16)
        a, b = x + 130, x + w - 86
        if i == 0:
            d = f"M{a} {yy} H{b}"
        else:
            step = (b - a) / 12
            pattern = {1: [0, 0, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1], 2: [0, 1, 0, 0, 1, 0, 0, 0, 1, 0, 0, 0],
                       3: [1] * 12, 4: [0, 0, 0, 1, 0, 0, 0, 0, 0, 1, 1, 0]}[i]
            d = f"M{a} {yy + 5}" + "".join(f" V{yy - 8 if p else yy + 5} h{step:.2f}" for p in pattern)
        s.path(d, tone, 2.2)
        s.text(x + w, yy + 5, what, "b6", 16, tone, "end")


CARDS = [
    ("taptrace", "TapTrace", "Winner, Samsung PRISM GenAI Hackathon 3.0 (solo)", True,
     ["Turns a vague phone complaint into one-tap", "fixes. The model may pick steps, never write them."], chart_bars),
    ("anxiaway", "AnxiAway", "Winner, Agentic AI Hackathon 2026", True,
     ["An anxiety-care prototype whose agent follows up", "and replans from what really happened."], chart_sources),
    ("pramaan", "Pramaan", "Special Prize, RAKSHAM Hackathon, IIT Delhi x Amazon", True,
     ["A proof layer for money messages: verifies what is", "genuine and shows what was changed."], chart_lanes),
    ("angiolens", "AngioLens", "Coronary risk per artery, on a 3D heart", False,
     ["Explains every prediction with SHAP, and marks", "the cases it is not confident about."], chart_auc),
    ("sentinel", "Sentinel-RAG", "Agentic retrieval that knows when not to answer", False,
     ["LangGraph, Qdrant, layered guardrails and", "an evaluation harness with intervals."], chart_refusals),
    ("faults", "Failure Injection Engine", "Go backend that breaks itself, then diagnoses why", False,
     ["Structured logs, Prometheus and Grafana,", "rule-based root cause, CI with race tests."], chart_faults),
]


def card(theme, phone, key, title, tag, award, desc, chart):
    s = Svg(720, 500, theme) if phone else Svg(1200, 270, theme)
    tone = "hold" if award else "mute"
    if phone:
        s.text(40, 76, title, "d8", 46, track=-0.015)
        s.text(40, 116, tag, "b6", 23, tone)
        s.lines(40, 160, desc, 34, face="b4", size=24, fill="mute")
        # charts are drawn on a 440px grid, then scaled up to stay legible on a phone
        s.body.append('<g transform="translate(46 226) scale(1.42)">')
        chart(s, 0, 0, 440)
        s.body.append("</g>")
    else:
        s.text(48, 88, title, "d8", 46, track=-0.015)
        s.text(48, 134, tag, "b6", 20, tone, max_w=600)
        s.lines(48, 184, desc, 32, face="b4", size=21, fill="mute", max_w=600)
        s.path("M676 36 V234", "line")
        chart(s, 712, 36, 440)
    s.save(f"{key}-{'phone' if phone else 'wide'}-{theme}.svg",
           f"{title}. {tag}. {' '.join(desc)}")


if __name__ == "__main__":
    for theme in THEMES:
        for phone in (False, True):
            hero(theme, phone)
            for c in CARDS:
                card(theme, phone, *c)
    print(len(list(OUT.glob("*.svg"))), "files")
