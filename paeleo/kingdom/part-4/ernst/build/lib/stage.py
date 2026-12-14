"""Kingdom IV · Ernst. The geography of the held scene on the 960x540 frame: the Kingdom IV score's STAGE
(part-4/tools/score.py, normalised units) mapped to pixels, and the few places this film decides for itself.

Held to the score (the meter reads them): every x of Number 13, the covers, the gate, the press's x and stroke, the
Terminus, the Hoser's head, the spray's box, the alarm, the cars. Decided here (documented in method.md):
  - the bed the idea lies on is a ledge of the pulpit at y = BED_Y (the score's 'anvil' is a point below it);
  - after the scene's gate, Number 13 walks on the bank above the river (feet at BANK_Y), not on the road among the
    cars, so he never stands in front of a lamp; his x is the score's;
  - the idea is laid in a collection plate on a pole that the pulpit lowers to him and lifts to the bed."""
W, H = 960, 540
ROAD_Y = 475                  # the line the cars stand on (score road_y .88)
RIVER_TOP = 448               # the torn seam between the bank and the river (Doré's sea)
GROUND_Y = 389                # score ground_y .72
BANK_Y = 446                  # Number 13's feet once he is out of the gate (on the bank above the cars)
N13_H = 64                    # Number 13's height in the scene, px (round 2: larger than the score's n13_h .09 -> 49, so he reads at phone size)
COVER_RX, COVER_RY = 21, 8    # cover_r .022 of the width; seen at a slant
PRESS_X = 691                 # score press x .72
# round 2 (repair 1): the blow lands. A stamped idea (a bulb) stands BULB_H tall on the bed; a full blow (score press 1.0)
# brings the die's lower edge exactly onto its top (PRESS_DOWN = BED_Y - BULB_H). The score's halt (press 0.72) leaves
# the die 0.28 x the stroke = 29 px above that landing height, and 59 px above the bed, where the moth lies in the gap.
BED_Y = 300                   # the ledge the ideas lie on
BULB_H = 30                   # a stamped idea standing on the bed
PRESS_DOWN = BED_Y - BULB_H   # 270: the die's lower edge at a full blow, on the bulb's top
PRESS_UP = PRESS_DOWN - 104   # 166: the die's lower edge at rest
DIE_W, DIE_H = 64, 28
FEED_X = 742                  # where the plate sets the idea down, beside the die, before the feed slides it under
MOTH_W = 46                   # the idea in the wide view (px across)
# the detail ('Fig. 2'), an engraved enlargement of the die and the bed at INSET_K x, hung in the sky (round 2, repair 2)
INSET = (176, 12, 426, 206)   # its box on the page
INSET_K = 2.2                 # its enlargement
INSET_C = (PRESS_X + 15, 258) # the scene point at its centre
SUPER = (538, 97, 864, 378)   # score superstructure box
GATE_X, GATE_Y0, GATE_Y1, GATE_HALF = 595, 302, 378, 24
TERMINUS_X, TERMINUS_TOP, TERMINUS_BASE = 768, 16, 108
HOSER = (451, 178)
SPRAY = (230, 205, 499, 421)
ALARM = (826, 130)


def px(p): return p[0] * W, p[1] * H
