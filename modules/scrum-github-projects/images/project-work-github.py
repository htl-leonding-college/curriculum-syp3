#!/usr/bin/env python3
"""Infographic: project work with GitHub repositories and Projects (own).

Regenerate: python3 project-work-github.py project-work-github.svg
"""
from html import escape
import sys

W = 1200
INK = "#21303F"
MUTED = "#5A6B7D"
LINE = "#7C93AD"
BLUE = "#EDF3FA"
BLUE_D = "#2F5D7E"
GREEN = "#E4F0E4"
GREEN_D = "#3D7A4A"
RED = "#F8E5E5"
RED_D = "#A33A3A"
YEL = "#FAF0D9"
YEL_D = "#B07D16"
FONT = "Helvetica, Arial, sans-serif"

out = []


def add(s):
    out.append(s)


def text(x, y, s, size=15, weight="normal", fill=INK, anchor="start", style="normal"):
    add(f'<text x="{x}" y="{y}" font-family="{FONT}" font-size="{size}" '
        f'font-weight="{weight}" font-style="{style}" fill="{fill}" '
        f'text-anchor="{anchor}">{escape(s)}</text>')


def lines(x, y, rows, size=14, gap=19, fill=INK, bullet=False, weight="normal", anchor="start"):
    for i, r in enumerate(rows):
        if bullet:
            add(f'<circle cx="{x + 4}" cy="{y + i * gap - size * 0.33:.1f}" r="2.6" fill="{fill}"/>')
            text(x + 14, y + i * gap, r, size, weight, fill)
        else:
            text(x, y + i * gap, r, size, weight, fill, anchor)


def box(x, y, w, h, fill="#FFFFFF", stroke=LINE, r=12, sw=1.3, dash=None):
    d = f' stroke-dasharray="{dash}"' if dash else ""
    add(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{fill}" '
        f'stroke="{stroke}" stroke-width="{sw}"{d}/>')


def section(y, h, num, title):
    box(30, y, W - 60, h, "#FFFFFF", "#C9D5E3", 16, 1.5)
    text(52, y + 36, f"{num}. {title}", 24, "bold")


def badge(x, y, n, fill=BLUE_D):
    add(f'<circle cx="{x}" cy="{y}" r="15" fill="{fill}"/>')
    text(x, y + 5.5, str(n), 16, "bold", "#FFFFFF", "middle")


def arrow(x1, y1, x2, y2, color=MUTED):
    add(f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{color}" '
        f'stroke-width="2" marker-end="url(#arr)"/>')


def chevron(x, y):
    add(f'<circle cx="{x}" cy="{y}" r="14" fill="{BLUE_D}"/>')
    add(f'<path d="M{x - 4},{y - 6} L{x + 3},{y} L{x - 4},{y + 6}" fill="none" '
        f'stroke="#FFFFFF" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round"/>')


# --- icons (drawn, 44 x 44 around a centre) --------------------------------
def icon_bg(cx, cy, fill=BLUE):
    add(f'<circle cx="{cx}" cy="{cy}" r="28" fill="{fill}" stroke="{LINE}" stroke-width="1.2"/>')


def icon_flag(cx, cy):
    icon_bg(cx, cy)
    add(f'<line x1="{cx - 9}" y1="{cy - 14}" x2="{cx - 9}" y2="{cy + 15}" stroke="{INK}" stroke-width="2.4" stroke-linecap="round"/>')
    add(f'<path d="M{cx - 9},{cy - 14} L{cx + 13},{cy - 8} L{cx - 9},{cy - 1} Z" fill="{BLUE_D}"/>')


def icon_cycle(cx, cy):
    icon_bg(cx, cy)
    add(f'<path d="M{cx + 12},{cy - 4} A13,13 0 1 0 {cx + 9},{cy + 9}" fill="none" stroke="{INK}" stroke-width="2.4" stroke-linecap="round"/>')
    add(f'<path d="M{cx + 6},{cy - 7} L{cx + 13},{cy - 3} L{cx + 15},{cy - 11}" fill="none" stroke="{INK}" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"/>')
    text(cx - 1, cy + 5, "2w", 12, "bold", BLUE_D, "middle")


def icon_check(cx, cy):
    icon_bg(cx, cy)
    for i in range(3):
        yy = cy - 11 + i * 10
        add(f'<rect x="{cx - 13}" y="{yy - 4}" width="8" height="8" rx="1.5" fill="#FFFFFF" stroke="{INK}" stroke-width="1.6"/>')
        add(f'<line x1="{cx - 1}" y1="{yy}" x2="{cx + 13}" y2="{yy}" stroke="{INK}" stroke-width="2" stroke-linecap="round"/>')
    add(f'<path d="M{cx - 12},{cy - 11} l2.5,2.5 l4.5,-5" fill="none" stroke="{GREEN_D}" stroke-width="2"/>')
    add(f'<path d="M{cx - 12},{cy - 1} l2.5,2.5 l4.5,-5" fill="none" stroke="{GREEN_D}" stroke-width="2"/>')


def icon_repo(cx, cy):
    icon_bg(cx, cy)
    add(f'<rect x="{cx - 11}" y="{cy - 14}" width="22" height="28" rx="3" fill="#FFFFFF" stroke="{INK}" stroke-width="2"/>')
    add(f'<line x1="{cx - 5}" y1="{cy - 14}" x2="{cx - 5}" y2="{cy + 14}" stroke="{INK}" stroke-width="2"/>')
    add(f'<circle cx="{cx + 3}" cy="{cy - 4}" r="2.5" fill="{BLUE_D}"/>')
    add(f'<circle cx="{cx + 3}" cy="{cy + 6}" r="2.5" fill="{BLUE_D}"/>')


def icon_issue(cx, cy):
    icon_bg(cx, cy)
    add(f'<circle cx="{cx}" cy="{cy}" r="13" fill="none" stroke="{GREEN_D}" stroke-width="2.6"/>')
    add(f'<circle cx="{cx}" cy="{cy}" r="3.5" fill="{GREEN_D}"/>')


def icon_board(cx, cy):
    icon_bg(cx, cy)
    add(f'<rect x="{cx - 15}" y="{cy - 13}" width="30" height="26" rx="3" fill="#FFFFFF" stroke="{INK}" stroke-width="2"/>')
    for i in range(3):
        xx = cx - 11 + i * 9
        add(f'<rect x="{xx}" y="{cy - 8}" width="6" height="{[14, 9, 5][i]}" rx="1" fill="{[BLUE_D, YEL_D, GREEN_D][i]}"/>')


def icon_milestone(cx, cy):
    icon_bg(cx, cy)
    add(f'<rect x="{cx - 14}" y="{cy - 3}" width="28" height="7" rx="3.5" fill="#FFFFFF" stroke="{INK}" stroke-width="1.8"/>')
    add(f'<rect x="{cx - 14}" y="{cy - 3}" width="18" height="7" rx="3.5" fill="{GREEN_D}"/>')
    text(cx, cy - 8, "M1", 11, "bold", INK, "middle")


def warn(cx, cy):
    add(f'<path d="M{cx},{cy - 15} L{cx + 16},{cy + 13} L{cx - 16},{cy + 13} Z" fill="#FFFFFF" '
        f'stroke="{RED_D}" stroke-width="2.4" stroke-linejoin="round"/>')
    add(f'<line x1="{cx}" y1="{cy - 5}" x2="{cx}" y2="{cy + 4}" stroke="{RED_D}" stroke-width="2.6" stroke-linecap="round"/>')
    add(f'<circle cx="{cx}" cy="{cy + 9}" r="1.7" fill="{RED_D}"/>')


# --- header ------------------------------------------------------------------
y = 30
add(f'<rect x="40" y="{y}" width="230" height="30" rx="15" fill="{BLUE_D}"/>')
text(155, y + 20, "SYP · YEAR 3 · OVERVIEW", 13, "bold", "#FFFFFF", "middle")
text(40, y + 92, "Project work on GitHub", 46, "bold")
text(40, y + 130, "Repository, issues and a board — from the charter to an archived change", 21, "bold", BLUE_D)
lines(40, y + 164, ["The repository holds what is true, the board shows where the work stands,",
                    "and the charter sets the frame. Nothing counts that is not in the repository."], 16, 22, MUTED)
# small board illustration, top right
bx, by = 860, 40
box(bx, by, 300, 170, BLUE, LINE, 14)
for i, (name, col, n) in enumerate([("Todo", "#FFFFFF", 2), ("In progress", "#FFFFFF", 1),
                                     ("In review", "#FFFFFF", 1), ("Done", GREEN, 3)]):
    cx = bx + 12 + i * 72
    box(cx, by + 14, 66, 142, col, LINE, 7, 1)
    text(cx + 33, by + 32, name, 10.5, "bold", INK, "middle")
    for k in range(n):
        box(cx + 6, by + 42 + k * 36, 54, 28, "#FFFFFF" if col != GREEN else "#F6FBF6", "#9FB2C6", 4, 1)
        add(f'<circle cx="{cx + 15}" cy="{by + 56 + k * 36}" r="4" fill="none" '
            f'stroke="{GREEN_D if col != GREEN else "#8250DF"}" stroke-width="1.6"/>')
        add(f'<line x1="{cx + 23}" y1="{by + 53 + k * 36}" x2="{cx + 52}" y2="{by + 53 + k * 36}" stroke="#9FB2C6" stroke-width="2"/>')
        add(f'<line x1="{cx + 23}" y1="{by + 60 + k * 36}" x2="{cx + 44}" y2="{by + 60 + k * 36}" stroke="#C9D5E3" stroke-width="2"/>')

# --- 1 three rhythms ------------------------------------------------------------
y = 245
section(y, 250, 1, "Three rhythms, each recorded in one place")
cards = [
    (icon_flag, "Milestone", "months", ["charter + GitHub milestone",
                                        "decided by client and supervisor",
                                        "checked at the milestone review"]),
    (icon_cycle, "Sprint", "two weeks", ["field “Sprint” on the board",
                                         "planned by the team",
                                         "sprint goal in the project README"]),
    (icon_check, "Task", "minutes to hours", ["a line in tasks.md of a change",
                                              "done by developer and agent",
                                              "ticked in the same commit"]),
]
cw = 343
for i, (ic, title, length, rows) in enumerate(cards):
    x = 52 + i * (cw + 33.5)
    box(x, y + 56, cw, 150, BLUE if i == 1 else "#FFFFFF", LINE, 12)
    badge(x + 2, y + 58, i + 1)
    ic(x + 48, y + 106)
    text(x + 90, y + 96, title, 21, "bold")
    text(x + 90, y + 118, length, 15, "bold", BLUE_D)
    lines(x + 90, y + 146, rows, 13.5, 19, INK, True)
    if i < 2:
        chevron(x + cw + 16, y + 131)
add(f'<rect x="300" y="{y + 216}" width="600" height="26" rx="8" fill="#FFFFFF" stroke="{LINE}" stroke-dasharray="5 4"/>')
text(600, y + 234, "One milestone spans several sprints; one sprint holds several changes.", 14, "normal", INK, "middle", "italic")

# --- 2 what lives where -----------------------------------------------------------
y = 515
section(y, 200, 2, "What lives where")
cards = [
    (icon_repo, "Repository", ["code, docs, specs/", "changes/ and archive/", "everything via pull request"]),
    (icon_issue, "Issues", ["one issue per change", "ideas, bugs, questions", "assignee = owner"]),
    (icon_board, "Project board", ["Status: Todo … Done", "views: Sprint, Backlog", "in the class organisation"]),
    (icon_milestone, "Milestones", ["names and dates from", "the charter", "progress = closed issues"]),
]
cw = 263
for i, (ic, title, rows) in enumerate(cards):
    x = 52 + i * (cw + 14)
    box(x, y + 56, cw, 124, "#FFFFFF", LINE, 12)
    ic(x + 42, y + 100)
    text(x + 82, y + 90, title, 18, "bold")
    lines(x + 82, y + 115, rows, 13, 18, INK)

# --- 3 the way of a change --------------------------------------------------------
y = 735
section(y, 230, 3, "The way of one change across the board")
steps = [
    ("Backlog", ["issue “add-export”", "milestone M1"], BLUE),
    ("Sprint planning", ["Sprint = current", "status Todo"], BLUE),
    ("In progress", ["branch", "feature/add-export"], YEL),
    ("In review", ["pull request", "“Closes #12”"], YEL),
    ("Merge + archive", ["into main,", "openspec archive"], BLUE),
    ("Done", ["issue closes,", "card moves itself"], GREEN),
]
sw_ = 170
for i, (title, rows, col) in enumerate(steps):
    x = 52 + i * (sw_ + 15)
    box(x, y + 60, sw_, 104, col, LINE, 12)
    badge(x + 2, y + 62, i + 1, GREEN_D if col == GREEN else BLUE_D)
    text(x + sw_ / 2, y + 96, title, 15.5, "bold", INK, "middle")
    lines(x + sw_ / 2, y + 122, rows, 13, 18, INK, anchor="middle")
    if i < 5:
        arrow(x + sw_ + 1, y + 112, x + sw_ + 13, y + 112)
add(f'<path d="M{52 + 3 * (sw_ + 15) + 40},{y + 166} C{52 + 3 * (sw_ + 15) + 40},{y + 196} '
    f'{52 + 2 * (sw_ + 15) + 120},{y + 196} {52 + 2 * (sw_ + 15) + 120},{y + 168}" fill="none" '
    f'stroke="{MUTED}" stroke-width="2" marker-end="url(#arr)"/>')
text(52 + 3 * (sw_ + 15) - 5, y + 212, "changes requested", 13, "normal", MUTED, "middle", "italic")
text(1148, y + 212, "Steps 1–5 by hand, step 6 automatic.", 13, "normal", MUTED, "end", "italic")

# --- 4 sprint rhythm  +  5 definition of done --------------------------------------
y = 985
box(30, y, 560, 250, "#FFFFFF", "#C9D5E3", 16, 1.5)
text(52, y + 36, "4. Every second lesson: end of a sprint", 22, "bold")
rows = [("Review", "filter sprint:@previous — what is archived? goal reached?"),
        ("Leftovers", "each open item: next sprint, or back to the backlog"),
        ("Retro", "one line each: keep · stop · try (project README)"),
        ("Planning", "next sprint goal, items from the top of the backlog")]
for i, (k, v) in enumerate(rows):
    yy = y + 76 + i * 42
    badge(70, yy - 5, i + 1)
    text(96, yy, k, 16, "bold")
    text(196, yy, v, 13.5)
text(52, y + 238, "Ten minutes. Between lessons, the board replaces the daily meeting.", 13.5, "normal", MUTED, "start", "italic")

box(610, y, 560, 250, GREEN, "#A9CBB0", 16, 1.5)
text(632, y + 36, "5. Done means …", 22, "bold")
dod = ["merged into main through a reviewed pull request",
       "archived with openspec archive — in the same pull request",
       "all tasks in tasks.md ticked, the check green",
       "the issue closed by the pull request, not by hand"]
for i, r in enumerate(dod):
    yy = y + 76 + i * 34
    add(f'<path d="M{640},{yy - 5} l5,5 l10,-11" fill="none" stroke="{GREEN_D}" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/>')
    text(666, yy, r, 15)
add(f'<rect x="632" y="{y + 206}" width="516" height="30" rx="8" fill="#FFFFFF" stroke="#A9CBB0"/>')
text(890, y + 226, "No story points: a change too large for a sprint is cut.", 14, "bold", GREEN_D, "middle")

# --- 6 pitfalls ---------------------------------------------------------------------
y = 1255
section(y, 260, 6, "Pitfalls")
pits = [("An issue per task", "tasks.md and the board", "tell different stories"),
        ("Closed by hand", "board says Done,", "main says otherwise"),
        ("“Closes #12” into a branch", "keywords act only on", "merges into main"),
        ("Forgotten leftovers", "past-sprint items vanish", "from both views"),
        ("Board updated the night before", "it shows the past,", "not the state"),
        ("Sprint planned full", "everything in progress,", "nothing done")]
pw = 357
for i, (t, a, b) in enumerate(pits):
    x = 52 + (i % 3) * (pw + 12)
    yy = y + 56 + (i // 3) * 98
    box(x, yy, pw, 86, RED, "#E2B4B4", 12)
    warn(x + 36, yy + 42)
    text(x + 70, yy + 30, t, 15.5, "bold")
    lines(x + 70, yy + 52, [a, b], 13.5, 18)

# --- 7 milestone review  +  quote -----------------------------------------------------
y = 1535
box(30, y, 640, 210, "#FFFFFF", "#C9D5E3", 16, 1.5)
text(52, y + 36, "7. At the milestone review, show …", 22, "bold")
rev = ["the milestone page: closed against open issues, and the due date",
       "the burn-up in Insights, sprint by sprint",
       "one change: from its issue to the pull request that closed it",
       "the archive: what was archived, when, with which tasks"]
for i, r in enumerate(rev):
    yy = y + 76 + i * 34
    badge(70, yy - 5, i + 1, YEL_D)
    text(96, yy, r, 14.5)

box(690, y, 480, 210, BLUE, LINE, 16, 1.5)
text(722, y + 78, "“", 80, "bold", BLUE_D)
lines(930, y + 82, ["Nothing is presented", "that is not in", "the repository."], 27, 36, INK, weight="bold", anchor="middle")
text(930, y + 190, "rule of every milestone review", 14, "normal", MUTED, "middle", "italic")

# --- footer ----------------------------------------------------------------------------
y = 1765
add(f'<rect x="0" y="{y}" width="{W}" height="55" fill="{BLUE_D}"/>')
text(40, y + 34, "Modules: scrum-github-projects · git-pull-requests · openspec-hands-on · review-milestone-1/2/3", 15, "bold", "#FFFFFF")
text(1160, y + 34, "own", 14, "normal", "#D6E2EE", "end")

H = 1820
svg = (f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">'
       f'<defs><marker id="arr" markerWidth="10" markerHeight="10" refX="8" refY="5" orient="auto">'
       f'<path d="M0,0 L10,5 L0,10 z" fill="{MUTED}"/></marker></defs>'
       f'<rect width="{W}" height="{H}" fill="#F7F9FC"/>' + "".join(out) + "</svg>")
open(sys.argv[1], "w").write(svg)
