#!/usr/bin/env python3
"""draw-pages.py: draws this home's placeholder mark and every banner from one figure, the facing pages. Standard library only.

    python3 -I scripts/draw-pages.py mark OUT.svg [light|dark|auto]      the mark, square, on a clear ground
    python3 -I scripts/draw-pages.py tile OUT.svg                        the mark on a deep tile, six lines (a tab icon, a footer)
    python3 -I scripts/draw-pages.py banner OUT.svg TITLE SUBTITLE ALT [--lit N] [--light] [--kicker WORDS]

The figure: an open book, drawn in lines. On the left page twelve firm lines, one for each repository of the home, set
like two short paragraphs. The fold. On the right page the same twelve lines, mirrored and dashed: kept, and not written.
--lit N makes line N (1 to 12) the bright one: the repository a banner is for.
Rules: motion only inside @media (prefers-reduced-motion: no-preference), everything outside it finished; no script, no
filter, no outside request; system fonts. It is a placeholder: nothing in it is taken from any logo, cover or picture of
Eric Osborne's, of a church's or of a publisher's.
"""
import sys
from html import escape

PRIMARY, DEEP, MID, TINT, ON, SOFT = "#4444b0", "#171642", "#322a94", "#eeeffc", "#a9b0f7", "#d5d9fd"
REACH = (.88, 1, .80, .95, .86, .46, .97, .83, 1, .76, .92, .38)      # how far each line runs from the fold: two paragraphs
SHORT = (.88, 1, .52, .97, .80, .40)                                  # the same idea in six lines, for the smallest sizes


def pages(cx, top, step, gap, width, w, colour, lit=0, bright="", dim="1", reach=REACH):
    """The two pages. cx is the fold; each line starts `gap` from it and runs up to `width`."""
    left, right = [], []
    for n, r in enumerate(reach, 1):
        y, on = top + step * (n - 1), n == lit
        ink = f'stroke="{bright if on else colour}"' + ("" if on or dim == "1" else f' stroke-opacity="{dim}"')
        far = gap + width * r
        left.append(f'<path class="w{n}" pathLength="100" d="M{cx - far:.1f} {y:.1f}H{cx - gap:.1f}" {ink}/>')
        right.append(f'<path d="M{cx + gap:.1f} {y:.1f}H{cx + far:.1f}" {ink}/>')
    foot = top + step * (len(reach) - 1)
    return (f'<g fill="none" stroke-width="{w}" stroke-linecap="round">{"".join(left)}'
            f'<g stroke-dasharray="0.1 {w * 2.1:.2f}">{"".join(right)}</g>'
            f'<path d="M{cx} {top - step * .9:.1f}V{foot + step * .9:.1f}" stroke="{colour}" stroke-width="{w * .5:.2f}"/></g>')


TITLE = "The facing pages: a placeholder mark for this home, to be replaced or refused"


def mark(mode="light"):
    colour = {"light": PRIMARY, "dark": ON}.get(mode, "currentColor")
    style = f"<style>svg{{color:{PRIMARY}}}@media (prefers-color-scheme: dark){{svg{{color:{ON}}}}}</style>" if mode == "auto" else ""
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 120 120" width="120" height="120"><title>{TITLE}</title>{style}'
            + pages(60, 16, 8, 7, 45, 3.6, colour) + "</svg>\n")


def tile():
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 120 120" width="120" height="120"><title>{TITLE}</title>'
            f'<rect width="120" height="120" rx="26" fill="{DEEP}"/>' + pages(60, 27, 13.2, 9, 32, 6.4, ON, reach=SHORT) + "</svg>\n")


def banner(title, sub, alt, lit=0, light=False, kicker="Eric-Osborne, a home set up by a friend"):
    g0, g1 = (TINT, "#ffffff") if light else (DEEP, "#090919")
    ink, soft, line = (DEEP, MID, PRIMARY) if light else (TINT, SOFT, ON)
    size = 46 if len(title) <= 24 else 38 if len(title) <= 32 else 30
    each, start = 11, 5.5                       # seconds are shared out in per cent, so every line is written once, in turn
    plays = "".join(f".w{n}{{stroke-dasharray:100 200;animation:w{n} 3.2s linear both}}" for n in range(1, 13))
    keys = "".join(f"@keyframes w{n}{{0%,{(n - 1) * 8:.1f}%{{stroke-dashoffset:100;stroke-opacity:0}}{(n - 1) * 8 + .1:.1f}%{{stroke-opacity:1}}"
                   f"{(n - 1) * 8 + start + each * .55:.1f}%,to{{stroke-dashoffset:0}}}}" for n in range(1, 13))
    words = sub.split("|")
    lines = "".join(f'<text x="64" y="{186 + 27 * k}" font-size="20" fill="{soft}">{escape(t)}</text>' for k, t in enumerate(words))
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="260" viewBox="0 0 1200 260" role="img" aria-labelledby="t d">
<title id="t">{escape(title)}</title>
<desc id="d">{escape(alt)} With reduced motion, the finished picture shows at once.</desc>
<style>
text{{font-family:"Helvetica Neue",Helvetica,Arial,sans-serif}}
/* Motion only for readers who have not asked for less. Outside this block everything is in its finished state. */
@media (prefers-reduced-motion: no-preference) {{
{plays}
}}
{keys}
</style>
<defs><linearGradient id="g" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{g0}"/><stop offset="1" stop-color="{g1}"/></linearGradient></defs>
<rect width="1200" height="260" fill="url(#g)"/>
{pages(980, 42, 16, 18, 126, 7, line, lit, ink, ".6" if lit else "1")}
<text x="64" y="84" font-size="16" fill="{line}">{escape(kicker)}</text>
<text x="62" y="{138}" font-size="{size}" font-weight="700" fill="{ink}">{escape(title)}</text>
{lines}
</svg>
'''


if __name__ == "__main__":
    a = sys.argv[1:]
    def opt(name, default=None):
        if name in a:
            i = a.index(name); v = a[i + 1]; del a[i:i + 2]; return v
        return default
    lit, kick = int(opt("--lit", 0)), opt("--kicker", "Eric-Osborne, a home set up by a friend")
    light = "--light" in a
    a = [x for x in a if x != "--light"]
    if len(a) < 2 or a[0] not in ("mark", "tile", "banner"):
        sys.exit(__doc__)
    text = tile() if a[0] == "tile" else mark(*a[2:3]) if a[0] == "mark" else banner(*a[2:5], lit=lit, light=light, kicker=kick)
    open(a[1], "w", encoding="utf-8").write(text)
    print(a[1])
