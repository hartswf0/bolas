"""Kingdom V · Ernst. The geography of the hill, shared by every passage from the stoves on, and the held scene's
restaging of the score's suggested stage (the measures are relational: tools/meter.py reads only label masks).

  The row: twelve stoves receding up the hill to the right, stove 0 nearest (lower left), stove 11 farthest. The line
  comes out of the well under the pump (left), runs through the Blowout Preventer (foreground, left of centre) and
  along the foot of the row to the far end, a branch into every stove but the seventh (index 6), whose stub is capped.
  "Far end first" is literal: the fires go out from the farthest stove back toward the preventer.
  The seep: the empty ground at the lower right, where nobody built anything.
Frame pixels, 960 x 540; the caption strip is the bottom 18 px."""
import math

W, H = 960, 540
CAP = 18
N = 12; HAND = 6
HORIZON = 250
NEAR = (392.0, 446.0); VAN = (1150.0, 236.0)
GAP = 2.2                       # the seventh stands a little apart from the next: room for the driver beside its door
U = [i + (GAP if i > HAND else 0.0) for i in range(N)]
Z = [1.0 + 1.5 * u / U[-1] for u in U]
H0 = 150.0


def stove_pos(i):
    z = Z[i]; return (VAN[0] + (NEAR[0] - VAN[0]) / z, VAN[1] + (NEAR[1] - VAN[1]) / z, H0 / z)


LINE_Y0 = NEAR[1] + 10          # the line along the row's foot, a little in front of the stoves
def line_pt(i):
    x, y, h = stove_pos(i); return (x, y + 10 / Z[i])


PUMP = dict(x=8, base=420, h=215, well=(36, 452))
PREV = dict(x=282, base=500, h=196)
SEEP = dict(x=812, y=482, rmax=84)
FEED = dict(x_off=.62)          # the driver stands to the right of the seventh stove, at its depth
