"""The certainty grammar for drawing what lies below the ground (Richmond Underground research).

One visual system for every view (plan, section, isometric), so a reader can tell at a glance how
well each thing is known. Two independent axes, using the words of "How it's made":

  WHERE (location in plan)  -> the INK of its outline
      measured   solid line          (a surveyed plan, a City CAD line, a measured drawing)
      inferred   dashed line         (OSM between known ends, a line read off an old map)
      guessed    dotted line         (placed by eye from a written description)

  HOW DEEP (depth below today's ground) -> the VERTICAL TREATMENT
      measured   a crisp bar or line at the depth; a range is a solid band over the range
      inferred   a hatched band (worked out from other measures: rail level from the portals)
      guessed    a ghost: outline only, faint, with a "?" (placed at a stated assumption)
      unknown    a curtain: a fading wash hanging from the surface, never a line at a depth

Colour stays with the family (water, rail, canal, burial, building, buried ground), never with
certainty, so the two are not confused. Sensitive features carry a small asterisk.

In isoscape's own cutaway engine parts already carry `confidence`: "drawn", "written",
"approximate". The mapping, if these views move into the engine: measured -> drawn,
inferred -> written, guessed and unknown -> approximate (with the curtain as a new treatment).
Made with Claude.
"""
import numpy as np
from matplotlib.patches import Polygon as MPoly, Rectangle

FAMILY = {'water': '#1d6fa5', 'rail': '#c2410c', 'canal': '#0f766e', 'burial': '#7e22ce',
          'build': '#475569', 'ground': '#a16207', 'mine': '#57340f'}
INK = {'measured': '-', 'inferred': (0, (6, 3)), 'guessed': (0, (1.2, 2.2))}
WORD = ('measured', 'inferred', 'guessed', 'unknown')


def word(text):
    t = (text or '').lower()
    for w in WORD:
        if t.startswith(w):
            return w
    return 'unknown'


def outline(ax, xs, ys, col, where, lw=1.8, z=5, closed=False):
    if closed:
        xs, ys = list(xs) + [xs[0]], list(ys) + [ys[0]]
    ax.plot(xs, ys, color=col, lw=lw, ls=INK[where], zorder=z, solid_capstyle='round')


def band(ax, x0, x1, top, bottom, col, depth, where='measured', z=4):
    """A vertical extent in a section (x along, y elevation): top and bottom are elevations."""
    xs, ys = [x0, x1, x1, x0], [top, top, bottom, bottom]
    if depth == 'measured':
        ax.add_patch(Rectangle((x0, bottom), x1 - x0, top - bottom, color=col, alpha=0.55, lw=0, zorder=z))
        outline(ax, xs, ys, col, where, lw=1.4, z=z + 1, closed=True)
    elif depth == 'inferred':
        ax.add_patch(Rectangle((x0, bottom), x1 - x0, top - bottom, fill=False, hatch='////', ec=col, lw=0, zorder=z))
        outline(ax, xs, ys, col, where, lw=1.4, z=z + 1, closed=True)
    elif depth == 'guessed':
        outline(ax, xs, ys, col, where, lw=1.0, z=z + 1, closed=True)
        ax.text((x0 + x1) / 2, (top + bottom) / 2, '?', color=col, ha='center', va='center', fontsize=13, weight='bold', alpha=0.8, zorder=z + 2)


def line_at(ax, x0, x1, y, col, depth, where='measured', z=5):
    """A single depth figure in a section: a crisp bar (measured) or its weaker forms."""
    if depth == 'measured':
        ax.plot([x0, x1], [y, y], color=col, lw=3.2, solid_capstyle='butt', zorder=z)
        if where != 'measured':   # location less sure than depth: bracket the place
            ax.plot([x0 - 6, x0 - 6, x1 + 6, x1 + 6], [y + 0.8, y, y, y + 0.8], color=col, lw=0.9, ls=INK[where], zorder=z)
    else:
        band(ax, x0, x1, y + 0.6, y - 0.6, col, depth, where, z)


def curtain(ax, x0, x1, ground, reach, col, z=3, steps=24):
    """Depth unknown: a wash hanging from the ground and fading out by `reach` meters down."""
    for k in range(steps):
        a = 0.32 * (1 - k / steps)
        y1, y2 = ground - reach * k / steps, ground - reach * (k + 1) / steps
        ax.add_patch(Rectangle((x0, y2), x1 - x0, y1 - y2, color=col, alpha=a, lw=0, zorder=z))


def key(ax, x, y, w=1.0, h=1.0):
    """Draw the 4 x 3 key (depth treatments across, location inks down) into axes coordinates."""
    cols = WORD
    rows = ('measured', 'inferred', 'guessed')
    col = '#44403c'
    cw, rh = w / (len(cols) + 1), h / (len(rows) + 1)
    for j, c in enumerate(cols):
        ax.text(x + cw * (j + 1.5), y + h - rh * 0.4, f'depth {c}', ha='center', fontsize=9, color=col, weight='bold')
    for i, r in enumerate(rows):
        yy = y + h - rh * (i + 1.5)
        ax.text(x + cw * 0.95, yy, f'place {r}', ha='right', va='center', fontsize=9, color=col, weight='bold')
        for j, c in enumerate(cols):
            x0, x1 = x + cw * (j + 1.15), x + cw * (j + 1.85)
            top, bot = yy + rh * 0.28, yy - rh * 0.28
            if c == 'unknown':
                curtain(ax, x0, x1, top, top - bot, col)
                outline(ax, [x0, x1], [top, top], col, r, lw=1.6)
            else:
                band(ax, x0, x1, top, bot, col, c, r)
