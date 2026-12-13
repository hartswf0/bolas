"""Kingdom II · Ernst. The held scene's geometry, read from the score (part-2/score/kingdom-ii-score.json, read only) and
the score's own functions (part-2/tools/score.py, loaded, never edited). Nothing here is restaged: the drawn path, the
plate, the bench, the pole and every time are the score's, at the score's scale (frame = 960 x 540)."""
import os, json, importlib.util as _iu

HERE = os.path.dirname(os.path.abspath(__file__))
PART = os.path.abspath(os.path.join(HERE, '..', '..', '..'))          # part-2/
SCORE_JSON = os.path.join(PART, 'score', 'kingdom-ii-score.json')
_sp = _iu.spec_from_file_location('k2score', os.path.join(PART, 'tools', 'score.py'))
SC = _iu.module_from_spec(_sp); _sp.loader.exec_module(SC)

W, H, FPS = 960, 540, 24
PATH = SC.PATH
STAGE = SC.STAGE
DUR = SC.DUR; N = int(DUR * FPS)
along, torch_u, eel_offset, frame, smooth = SC.along, SC.torch_u, SC.eel_offset, SC.frame, SC.smooth
DRAW, CUT, FREE, PIERCE, HAND_GONE, MOVE, AT_POLE, VULT = SC.DRAW, SC.CUT, SC.FREE, SC.PIERCE, SC.HAND_GONE, SC.MOVE, SC.AT_POLE, SC.VULT
WAY_T = SC.WAY_T


def px(p): return (p[0] * W, p[1] * H)


def box_px(b): return (b[0] * W, b[1] * H, b[2] * W, b[3] * H)


PLATE = box_px(STAGE['plate']); BENCH = box_px(STAGE['bench'])
POLE = dict(x=STAGE['pole']['x'] * W, top=STAGE['pole']['top'] * H, base=STAGE['pole']['base'] * H)
C0 = (sum(p[0] for p in PATH) / len(PATH) * W, sum(p[1] for p in PATH) / len(PATH) * H)


def score_json():
    return json.load(open(SCORE_JSON))
