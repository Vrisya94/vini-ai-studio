"""STEP13 additive world-space panel, limited to validated Number Learning plans."""
from PIL import Image, ImageDraw
from asset_loader import need
PANEL={'z':10,'box_ltrb':[.41,.23,.91,.72],'fill':'#FFF4E0','outline':'#BCA77D','scope':'TPL-ANIM-NUMBER-001'}

def enabled(session):
    return session.kind=='generated' and session.plan['brief']['template_id']==PANEL['scope']

def draw_panel(canvas,state):
    need(state['camera']=={'center_xy':[.5,.5],'zoom':1},'number panel requires static camera')
    W,H=canvas.size; l,t,r,b=PANEL['box_ltrb'];box=[round(l*W),round(t*H),round(r*W)-1,round(b*H)-1]
    ImageDraw.Draw(canvas).rounded_rectangle(box,radius=round(H*.018),fill=PANEL['fill'],outline=PANEL['outline'],width=max(1,round(H/540)))
    return dict(PANEL)
