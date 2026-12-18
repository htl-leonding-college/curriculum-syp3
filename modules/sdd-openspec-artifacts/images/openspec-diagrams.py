#!/usr/bin/env python3
"""The two openspec diagrams of this module (own).

Regenerate: python3 openspec-diagrams.py
writes openspec-workflow.svg and openspec-changes.svg next to this script.
"""
from html import escape
from pathlib import Path

INK = "#21303F"
MUTED = "#5A6B7D"
LINE = "#7C93AD"
BLUE = "#EDF3FA"
BLUE_M = "#C9DCEF"
GREEN = "#E4F0E4"
GREEN_D = "#3D7A4A"
RED_D = "#C25B5B"
YEL = "#FAF0D9"
YEL_M = "#F3DDA6"
YEL_D = "#B07D16"
GREY = "#E3E8EE"
SKIN = "#F3D9C4"
HAIR = "#8A5A3C"
SANS = "Helvetica, Arial, sans-serif"
MONO = "Menlo, Consolas, 'DejaVu Sans Mono', monospace"


class Svg:
    def __init__(self, w, h):
        self.w, self.h, self.out = w, h, []

    def add(self, s):
        self.out.append(s)

    def text(self, x, y, s, size=20, weight="normal", fill=INK, font=SANS):
        self.add(f'<text x="{x}" y="{y}" font-family="{font}" font-size="{size}" '
                 f'font-weight="{weight}" fill="{fill}" text-anchor="middle">{escape(s)}</text>')

    def rect(self, x, y, w, h, fill="#FFFFFF", r=6, stroke=INK, sw=2):
        self.add(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" '
                 f'fill="{fill}" stroke="{stroke}" stroke-width="{sw}"/>')

    def circle(self, x, y, r, fill="#FFFFFF", stroke=INK, sw=2):
        self.add(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"/>')

    def path(self, d, fill="none", stroke=INK, sw=2):
        self.add(f'<path d="{d}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}" '
                 f'stroke-linecap="round" stroke-linejoin="round"/>')

    def line(self, x1, y1, x2, y2, stroke=LINE, sw=3):
        self.path(f"M{x1},{y1} L{x2},{y2}", stroke=stroke, sw=sw)

    def arrow(self, x1, y1, x2, y2):
        self.add(f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{INK}" '
                 f'stroke-width="3" marker-end="url(#arr)"/>')

    def command(self, x, y, name):
        self.text(x, y, name, 18, "bold", INK, MONO)

    def save(self, path, title):
        Path(path).write_text(
            f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {self.w} {self.h}" '
            f'width="{self.w}" height="{self.h}" role="img">\n<title>{escape(title)}</title>\n'
            '<defs><marker id="arr" markerWidth="5" markerHeight="5" refX="3.6" refY="2.5" orient="auto">'
            f'<path d="M0,0 L5,2.5 L0,5 Z" fill="{INK}"/></marker></defs>\n'
            f'<rect width="{self.w}" height="{self.h}" fill="#FFFFFF"/>\n'
            + "\n".join(self.out) + "\n</svg>\n", encoding="utf-8")


# --- drawings, each around a centre (x, y) ----------------------------------
def person(s, x, y):
    s.path(f"M{x - 34},{y + 52} C{x - 34},{y + 14} {x + 34},{y + 14} {x + 34},{y + 52} Z", BLUE_M)
    s.circle(x, y - 8, 23, SKIN)
    s.path(f"M{x - 24},{y - 8} C{x - 28},{y - 42} {x + 28},{y - 42} {x + 24},{y - 8} "
           f"C{x + 14},{y - 22} {x - 10},{y - 18} {x - 24},{y - 8} Z", HAIR)


def idea(s, x, y):
    s.circle(x, y, 34, YEL)
    s.circle(x + 12, y + 45, 6, YEL)
    s.circle(x + 5, y + 60, 3.5, YEL)
    s.path(f"M{x - 7},{y + 8} C{x - 22},{y - 6} {x - 12},{y - 22} {x},{y - 22} "
           f"C{x + 12},{y - 22} {x + 22},{y - 6} {x + 7},{y + 8} Z", YEL_M)
    s.line(x - 6, y + 14, x + 6, y + 14, INK, 2.5)
    s.line(x - 4, y + 20, x + 4, y + 20, INK, 2.5)


def robot(s, x, y):
    s.path(f"M{x - 30},{y + 52} L{x - 30},{y + 34} Q{x - 30},{y + 22} {x - 18},{y + 22} "
           f"L{x + 18},{y + 22} Q{x + 30},{y + 22} {x + 30},{y + 34} L{x + 30},{y + 52} Z", GREY)
    s.line(x, y - 32, x, y - 42, INK, 2)
    s.circle(x, y - 45, 3.5, YEL_M)
    s.rect(x - 27, y - 32, 54, 46, GREY, 12)
    s.rect(x - 19, y - 24, 38, 30, GREEN, 7, INK, 1.5)
    s.circle(x - 8, y - 12, 2.6, INK, INK, 0)
    s.circle(x + 8, y - 12, 2.6, INK, INK, 0)
    s.path(f"M{x - 7},{y - 3} Q{x},{y + 3} {x + 7},{y - 3}", sw=2)
    s.rect(x - 9, y + 32, 18, 10, GREEN, 3, INK, 1.5)


def bubble(s, x, y, fill, left=True, w=62, h=40):
    d = -1 if left else 1
    s.path(f"M{x + d * 20},{y + h / 2 - 5} L{x + d * 30},{y + h / 2 + 13} L{x + d * 4},{y + h / 2 - 1}", fill)
    s.add(f'<ellipse cx="{x}" cy="{y}" rx="{w / 2}" ry="{h / 2}" fill="{fill}" stroke="{INK}" stroke-width="2"/>')
    s.path(f"M{x + d * 19},{y + h / 2 - 7} L{x + d * 5},{y + h / 2 - 3}", stroke=fill, sw=4)
    for k in (-12, 0, 12):
        s.circle(x + k, y, 2.6, MUTED, MUTED, 0)


def discussion(s, x, y):
    bubble(s, x - 28, y - 56, BLUE_M, True)
    bubble(s, x + 24, y - 46, YEL, False)
    person_small(s, x - 44, y + 26)
    robot_small(s, x + 44, y + 26)


def person_small(s, x, y):
    s.add(f'<g transform="translate({x},{y}) scale(0.72)">')
    person(s, 0, 0)
    s.add("</g>")


def robot_small(s, x, y):
    s.add(f'<g transform="translate({x},{y}) scale(0.72)">')
    robot(s, 0, 0)
    s.add("</g>")


def document(s, x, y, w=84, h=108, fill="#FFFFFF"):
    l, t, f = x - w / 2, y - h / 2, 20
    s.path(f"M{l},{t} L{l + w - f},{t} L{l + w},{t + f} L{l + w},{t + h} L{l},{t + h} Z", fill)
    s.path(f"M{l + w - f},{t} L{l + w - f},{t + f} L{l + w},{t + f}", GREY)


def doc_lines(s, x, y, rows, w=56, colours=None):
    for i in range(rows):
        c = colours[i] if colours else LINE
        s.line(x - w / 2, y + i * 13, x + w / 2 - (14 if i % 3 == 2 else 0), y + i * 13, c, 3)


def window(s, x, y, w=130, h=96, bar=BLUE_M):
    l, t = x - w / 2, y - h / 2
    s.rect(l, t, w, h, "#FFFFFF", 7)
    s.path(f"M{l},{t + 18} L{l},{t + 7} Q{l},{t} {l + 7},{t} L{l + w - 7},{t} "
           f"Q{l + w},{t} {l + w},{t + 7} L{l + w},{t + 18} Z", bar)
    for k, c in enumerate((RED_D, YEL_D, GREEN_D)):
        s.circle(l + 12 + k * 11, t + 9, 3, c, c, 0)
    return l, t


def app(s, x, y):
    l, t = window(s, x, y)
    s.rect(l + 10, t + 28, 42, 30, BLUE, 3, LINE, 1.5)
    for k in range(3):
        s.line(l + 62, t + 32 + k * 12, l + 116, t + 32 + k * 12)
    for k in range(2):
        s.line(l + 12, t + 70 + k * 12, l + 80, t + 70 + k * 12)


def tick(s, x, y):
    s.circle(x, y, 17, GREEN, GREEN_D, 2)
    s.path(f"M{x - 8},{y} L{x - 2},{y + 7} L{x + 9},{y - 7}", stroke=GREEN_D, sw=4)


def gear(s, x, y):
    for k in range(8):
        s.add(f'<rect x="{x - 5}" y="{y - 25}" width="10" height="12" rx="2" fill="{GREY}" '
              f'stroke="{INK}" stroke-width="2" transform="rotate({k * 45} {x} {y})"/>')
    s.circle(x, y, 17, GREY)
    s.circle(x, y, 7, "#FFFFFF")


def drawer(s, x, y):
    s.path(f"M{x - 52},{y} L{x - 38},{y - 46} L{x + 38},{y - 46} L{x + 52},{y} Z", GREY)
    for k in range(3):
        s.rect(x - 34 + k * 2, y - 38 + k * 11, 68 - k * 4, 34, YEL_M, 4, INK, 1.6)
    s.rect(x - 52, y, 104, 50, YEL, 6)
    s.path(f"M{x - 14},{y + 20} L{x - 14},{y + 30} L{x + 14},{y + 30} L{x + 14},{y + 20}", sw=3)


# --- 1: the workflow --------------------------------------------------------
def workflow(path):
    s = Svg(1200, 365)
    s.text(600, 54, "The openspec workflow", 32, "bold")
    y = 230
    xs = (95, 440, 785, 1105)
    idea(s, xs[0] + 6, y - 94)
    person(s, xs[0], y + 18)
    s.text(xs[0], y + 110, "Idea", 22)
    discussion(s, xs[1], y)
    s.text(xs[1], y + 88, "Discussion", 22)
    s.text(xs[1], y + 114, "with the AI agent", 22)
    document(s, xs[2], y)
    doc_lines(s, xs[2], y - 22, 6)
    s.text(xs[2], y + 88, "Specification", 22)
    app(s, xs[3], y)
    tick(s, xs[3] + 62, y + 46)
    s.text(xs[3], y + 88, "Application", 22)
    for a, b, name in ((150, 345, "/openspec-explore"), (545, 728, "/openspec-propose"),
                       (842, 1026, "/openspec-apply-change")):
        s.arrow(a, y, b, y)
    s.command(246, y - 16, "/openspec-explore")
    s.command(636, y - 16, "/openspec-propose")
    s.command(932, y - 34, "/openspec-")
    s.command(932, y - 14, "apply-change")
    gear(s, 932, y - 86)
    s.save(path, "The openspec workflow")


# --- 2: the life of a change ------------------------------------------------
def changes(path):
    s = Svg(1100, 640)
    s.text(550, 54, "The life of a change", 32, "bold")
    xs = (140, 550, 960)
    y1, y2 = 200, 520
    # upper row, left to right
    app(s, xs[0] - 34, y1)
    document(s, xs[0] + 78, y1, 70, 92)
    doc_lines(s, xs[0] + 78, y1 - 16, 5, 46)
    s.text(xs[0] - 34, y1 + 78, "app", 18, fill=MUTED)
    s.text(xs[0] + 78, y1 + 78, "spec", 18, fill=MUTED)
    s.text(xs[0], y1 + 106, "Input and context", 22)
    discussion(s, xs[1], y1)
    s.text(xs[1], y1 + 106, "Discussion", 22)
    document(s, xs[2], y1, 92, 116, YEL)
    s.text(xs[2] - 18, y1 - 18, "Δ", 32, "bold")
    doc_lines(s, xs[2], y1 + 6, 4, 60, (GREEN_D, RED_D, GREEN_D, LINE))
    s.text(xs[2], y1 + 106, "Delta specification", 22)
    s.arrow(268, y1, 448, y1)
    s.command(356, y1 - 16, "/openspec-explore")
    s.arrow(656, y1, 896, y1)
    s.command(772, y1 - 16, "/openspec-propose")
    # down on the right
    s.arrow(xs[2], y1 + 126, xs[2], y2 - 66)
    s.command(xs[2] - 138, (y1 + y2) / 2 + 37, "/openspec-apply-change")
    gear(s, xs[2] + 48, (y1 + y2) / 2 + 31)
    # lower row, right to left
    l, t = window(s, xs[2], y2, 146, 106)
    s.rect(l + 10, t + 28, 36, 28, BLUE, 3, LINE, 1.5)
    s.rect(l + 54, t + 28, 36, 28, GREEN, 3, GREEN_D, 2)
    s.rect(l + 98, t + 28, 36, 28, BLUE, 3, LINE, 1.5)
    s.line(l + 12, t + 72, l + 134, t + 72)
    s.circle(l + 84, t + 72, 6, GREEN, GREEN_D, 2)
    s.line(l + 12, t + 90, l + 100, t + 90)
    tick(s, xs[2] + 70, y2 + 48)
    s.text(xs[2], y2 + 96, "Changes in the app", 22)
    document(s, xs[1], y2, 150, 124, GREEN)
    s.text(xs[1], y2 - 14, "new spec =", 19, "bold")
    s.text(xs[1], y2 + 12, "old spec", 19)
    s.text(xs[1], y2 + 38, "+ Δ spec", 19)
    s.text(xs[1], y2 + 96, "Updated specification", 22)
    drawer(s, xs[0], y2)
    s.text(xs[0], y2 + 96, "Archive", 22)
    s.arrow(876, y2, 640, y2)
    s.command(760, y2 - 36, "/openspec-")
    s.command(760, y2 - 16, "sync-specs")
    s.arrow(462, y2, 212, y2)
    s.command(338, y2 - 36, "/openspec-")
    s.command(338, y2 - 16, "archive-change")
    s.save(path, "The life of a change")


if __name__ == "__main__":
    here = Path(__file__).resolve().parent
    workflow(here / "openspec-workflow.svg")
    changes(here / "openspec-changes.svg")
