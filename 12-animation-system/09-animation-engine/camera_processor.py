"""World to screen coordinate transform (STEP7); screen overlays bypass camera."""
import math
from asset_loader import need
def camera_point(x,y,c,W,H):
    z=c['zoom'];cx,cy=c['center_xy'];need(1<=z<=1.12 and all(math.isfinite(v) for v in (cx,cy,z)),'camera state')
    return W/2+z*(x-cx*W),H/2+z*(y-cy*H)
