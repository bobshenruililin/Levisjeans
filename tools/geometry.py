"""Fixed geometry of the one pair ("anatomy of one pair").

Single source of truth for:
  - the composition guide Astra uses as a layout reference for M0,
  - the edit regions D1-D9 (masks for compositing),
  - the anchor points the red thread joins, the map labels and the minimap.

Design space: a 3000 x 4500 canvas (2:3 portrait, the native ChatGPT portrait
ratio). The pair is front-facing, waistband at top, hems at bottom.
"Left" and "right" always mean AS THE AUDIENCE SEES IT.

After M0 arrives, measure four landmarks (waistband top-left, waistband
top-right, left hem outer-bottom, right hem outer-bottom) and set
M0_FIT in anatomy.json; every coordinate is re-mapped through that fit.
"""
import json, os

W, H = 3000, 4500
CX = 1500
# vertical frame of the pair (waistband top -> hem bottom): 82% of canvas height
TOP, BOT = 405, 4095            # 3690 px  ~ 108 cm outseam  -> 34.2 px/cm
PXCM = (BOT - TOP) / 108.0

def cm(v):
    return v * PXCM

def y_at(cm_down):
    return TOP + cm(cm_down)

# ---- outline (audience-left half, top to bottom); mirrored for the right ----
WAIST_HALF = cm(20.5)           # W32 flat waist ~41 cm
HIP_HALF = cm(26.0)
CROTCH_Y = y_at(29)             # front rise
KNEE_Y = y_at(29 + 36)
HEM_Y = BOT
HEM_W = cm(21)
HEM_GAP = cm(7)

def half_outline():
    """Points of the audience-left outer edge, waist -> hem, then inseam back up to crotch."""
    wb = y_at(4)
    pts = [
        (CX - WAIST_HALF, TOP),
        (CX - WAIST_HALF - cm(0.4), wb),
        (CX - cm(23.0), y_at(9)),
        (CX - cm(25.2), y_at(14)),
        (CX - HIP_HALF, y_at(20)),
        (CX - HIP_HALF + cm(0.2), CROTCH_Y),
        (CX - HIP_HALF + cm(0.6), KNEE_Y),
        (CX - HIP_HALF + cm(1.0), HEM_Y),          # hem outer
        (CX - HEM_GAP / 2, HEM_Y),                 # hem inner
        (CX - cm(1.0), CROTCH_Y + cm(1.5)),        # inseam top
        (CX, CROTCH_Y),                            # crotch point
    ]
    return pts

def mirror(pts):
    return [(2 * CX - x, y) for x, y in pts]

def outline():
    left = half_outline()
    right = mirror(left)
    # left outer down, left inseam up to crotch, right inseam down, right outer up
    return left[:-1] + [left[-1]] + list(reversed(right[:-1]))

# ---- landmarks ----
WB_BOTTOM = y_at(4)
LOOPS = [CX - cm(12.5), CX + cm(12.5), CX - WAIST_HALF + cm(1.2), CX + WAIST_HALF - cm(1.2)]
POCKET_TOP_L = (CX - cm(11), WB_BOTTOM)
POCKET_SIDE_L = (CX - cm(24.8), y_at(15))
COIN_L = (CX - cm(18.5), WB_BOTTOM + cm(0.3), CX - cm(12.3), y_at(11))
KNEE_L = (CX - cm(13.0), KNEE_Y)
KNEE_R = (2 * CX - KNEE_L[0], KNEE_Y)
HEM_L = (CX - cm(14.0), HEM_Y - cm(1.3))
HEM_R = (2 * CX - HEM_L[0], HEM_L[1])

# ---- the ten parts (talk order) ----
# region = edit window (x0, y0, x1, y1); anchor = where the thread/leader lands.
PARTS = [
    dict(id="tag",     file="D4-tag",       side="intro",  label="The record",
         region=(CX - cm(13.5), TOP - cm(2.5), CX - cm(2.0), y_at(13.5)),
         anchor=(CX - cm(6.6), y_at(10.5)), speaker="Bob"),
    dict(id="cotton",  file="D1-cotton",    side="before", label="Cotton",
         region=(CX - cm(27.0), TOP - cm(2.5), CX - cm(13.7), y_at(11.5)),
         anchor=(CX - cm(18.5), y_at(6.5)), speaker="Netanya"),
    dict(id="knee",    file="D3-knee",      side="before", label="The worn knee",
         region=(CX - cm(21.5), KNEE_Y - cm(7), CX - cm(3.5), KNEE_Y + cm(7)),
         anchor=KNEE_L, speaker="Netanya"),
    dict(id="hand",    file="D2-hand",      side="before", label="A worker's hand",
         region=(CX - cm(23.5), y_at(15.5), CX - cm(5.0), y_at(28)),
         anchor=(CX - cm(14.5), y_at(21)), speaker="Megan"),
    dict(id="rivet",   file="D5-rivet",     side="usage",  label="The rivet",
         region=(CX + cm(19.5), y_at(10.5), CX + cm(28.0), y_at(19.5)),
         anchor=(2 * CX - POCKET_SIDE_L[0] - cm(0.6), POCKET_SIDE_L[1] - cm(0.4)), speaker="Ian"),
    dict(id="culture", file="D6-culture",   side="usage",  label="The look",
         region=(CX + cm(4.0), y_at(31), CX + cm(24.5), y_at(56)),
         anchor=(CX + cm(14.0), y_at(43)), speaker="Ian"),
    dict(id="care",    file="D7-carelabel", side="usage",  label="Care label",
         region=(CX + cm(13.0), TOP - cm(5.5), CX + cm(21.5), y_at(3.5)),
         anchor=(CX + cm(17.0), TOP - cm(1.0)), speaker="Sylvia"),
    dict(id="wallet",  file="D8-wallet",    side="usage",  label="Wallet & receipt",
         region=(CX + cm(8.5), y_at(4.3), CX + cm(19.2), y_at(13.5)),
         anchor=(CX + cm(14.0), y_at(8.5)), speaker="Sylvia"),
    dict(id="hems",    file="D9-hems",      side="after",  label="Two hems, two futures",
         region=(CX - cm(29.0), HEM_Y - cm(9), CX + cm(31.0), HEM_Y + cm(7)),
         anchor=((HEM_L[0] + HEM_R[0]) / 2, HEM_Y + cm(3.5)), speaker="Yewon"),
]
PART = {p["id"]: p for p in PARTS}

# ---- calibration to the real M0 (overrides the guide geometry when present) ----
_CAL = os.path.join(os.path.dirname(__file__), "..", "assets", "anatomy", "anatomy-m0.json")
CALIBRATED = False
if os.path.exists(_CAL):
    _c = json.load(open(_CAL))
    _k = W / _c["size"][0]                      # M0 px -> design space (both 2:3)
    for _id, _v in _c["parts"].items():
        PART[_id]["region"] = tuple(v * _k for v in _v["region"])
        PART[_id]["anchor"] = tuple(v * _k for v in _v["anchor"])
    HEM_L = tuple(v * _k for v in _c["hems"]["left"])
    HEM_R = tuple(v * _k for v in _c["hems"]["right"])
    KNEE_L = PART["knee"]["anchor"]
    KNEE_R = tuple(v * _k for v in _c["knee_right"])
    CALIBRATED = True

# red-thread route: talk order; 'harbour' revisits the tag (Megan, slide 21);
# the conclusion closes the loop back to the tag (the decision-makers).
THREAD = ["tag", "cotton", "knee", "hand", "tag*", "rivet", "culture", "care", "wallet",
          "hemL", "hemR", "tag"]

def point(key):
    if key == "hemL":
        return HEM_L
    if key == "hemR":
        return HEM_R
    return PART[key.rstrip("*")]["anchor"]

SECTIONS = [
    dict(n="01", key="intro",  name="Introduction",          speakers="Bob"),
    dict(n="02", key="before", name="Before consumption",    speakers="Netanya · Megan"),
    dict(n="03", key="usage",  name="Usage & consumption",   speakers="Ian · Sylvia"),
    dict(n="04", key="after",  name="After consumption",     speakers="Yewon"),
    dict(n="05", key="concl",  name="Conclusion & suggestions", speakers="Hanson"),
]

def export(path):
    data = dict(
        canvas=dict(w=W, h=H, note="2:3 portrait design space; audience left/right"),
        pair_box=dict(x0=CX - HIP_HALF, y0=TOP, x1=CX + HIP_HALF, y1=BOT),
        parts=[dict(p, region_norm=[p["region"][0] / W, p["region"][1] / H, p["region"][2] / W, p["region"][3] / H],
                    anchor_norm=[p["anchor"][0] / W, p["anchor"][1] / H]) for p in PARTS],
        thread=THREAD,
        hems=dict(left=HEM_L, right=HEM_R),
        m0_fit=None,
    )
    with open(path, "w") as f:
        json.dump(data, f, indent=1)

if __name__ == "__main__":
    export(os.path.join(os.path.dirname(__file__), "..", "assets", "anatomy", "anatomy.json"))
    print("ok")
