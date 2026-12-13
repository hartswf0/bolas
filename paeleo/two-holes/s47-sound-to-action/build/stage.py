"""SCION 47 · the stage: pixel coordinates (960 x 540, y down) of everything the sound acts on. Shared by the sound score
(for panning and perspective) and the picture. The score's suggested stage is re-staged here; the relations the brief fixes
are kept: the square hole is above the first, and the hook comes down the line to stop above the thirteenth."""
import math

W, H, FPS = 960, 540, 24
ROAD_Y = 488                      # centre line of the road (the Mechanical River)
CAR_W, CAR_H = 46, 20
SAW = dict(x=118, base=404, top=212, hinge=(118, 206), arm=205)
TOWER = dict(x=430, base=338, top=262)
STITCHER = dict(x=872, base=430, top=222, shoulder=(872, 222), l1=150, l2=142)
HOLE1 = dict(cx=420, cy=104, rx=152, ry=60)
HOLE2 = dict(cx=742, cy=50, half=36)
STATIONS = [(214 + 38.5 * i, 212 + 20 * math.sin(math.pi * i / 11)) for i in range(12)]
THIRTEENTH = (742, 302)
HOOK_TOP0 = HOLE2['cy'] + HOLE2['half'] + 2      # where the hook starts, just under the square hole
HOOK_STOP = 252                                  # the hook's lowest point when it stops (above the thirteenth's head)
JUNCTION = (742, 150)                            # where the strings to the twelve leave the line
SWAY_PX = 13.0                                   # sway amplitude at the station
SHAPES = ['fa', 'sol', 'la', 'mi']               # four-shape notation: triangle, oval, rectangle, diamond; the thirteenth is 'do'

def car_x(i, t, go=28.0, crawl=0.003, acc=0.06):
    """the river, in pixels: thirteen cars nose to tail crawling; after the engines rise at `go` they move on"""
    base = 0.06 + 0.068 * i
    x = base + crawl * t + (0.5 * acc * (t - go) ** 2 if t > go else 0.0)
    return x * W

def pan_of(x): return max(-1.0, min(1.0, (x - W / 2) / (W / 2)))
