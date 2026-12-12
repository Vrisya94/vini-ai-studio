"""Fixed-screen title/body renderer. Font supplied by runtime, never embedded."""
from PIL import ImageDraw,ImageFont
from asset_loader import need

def draw_text(image,layers,font_path):
    W,H=image.size;d=ImageDraw.Draw(image);stats=[]
    for layer in sorted(layers,key=lambda x:x['z']):
        l,t,r,b=layer['box_ltrb'];x0,y0,x1,y1=round(l*W),round(t*H),round(r*W),round(b*H);pad=max(4,round(H*.012));aw=x1-x0-2*pad;ah=y1-y0-2*pad;text=layer['text'];need(isinstance(text,str) and text.strip() and len(text)<=240,'invalid screen text');chosen=None
        for px in range(min(round(H*.047),ah),max(12,round(H*.022))-1,-1):
            font=ImageFont.truetype(str(font_path),px);lines=[];line=''
            for word in text.split():
                q=(line+' '+word).strip()
                if d.textlength(q,font=font)>aw and line:lines.append(line);line=word
                else:line=q
            if line:lines.append(line)
            if any(d.textlength(q,font=font)>aw for q in lines):continue
            content='\n'.join(lines);box=d.multiline_textbbox((0,0),content,font=font,spacing=3,align='center');bw,bh=box[2]-box[0],box[3]-box[1]
            if bw<=aw and bh<=ah:chosen=(font,content,box,bw,bh,px);break
        need(chosen is not None,'screen text does not fit minimum font: '+layer['track_id']);font,content,box,bw,bh,px=chosen
        d.rounded_rectangle((x0,y0,x1-1,y1-1),radius=pad,fill='#FFF4E0',outline='#BCA77D',width=max(1,round(H/540)))
        d.multiline_text(((x0+x1-bw)/2-box[0],(y0+y1-bh)/2-box[1]),content,font=font,fill='#24463A',spacing=3,align='center')
        stats.append({'track_id':layer['track_id'],'font_px':px,'lines':len(content.splitlines()),'slot_px':[x0,y0,x1,y1]})
    return stats
