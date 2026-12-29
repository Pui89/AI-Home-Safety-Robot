from pathlib import Path
from xml.sax.saxutils import escape

OUT = Path(__file__).with_name("AI_HOME_REV_X1_ENVELOPE_REFERENCE_ONLY.svg")
S = 1.2
W, D, H = 270*S, 320*S, 304*S
parts = [
'<svg xmlns="http://www.w3.org/2000/svg" width="1400" height="1180" viewBox="0 0 1400 1180">',
'<rect width="1400" height="1120" fill="#fff"/>',
'<style>text{font-family:Arial,sans-serif;fill:#18212b}.title{font-size:30px;font-weight:bold}.sub{font-size:18px}.view{font-size:22px;font-weight:bold}.dim{font-size:17px}.note{font-size:16px}.edge{fill:#f5f8fb;stroke:#18212b;stroke-width:2}.dimline{stroke:#235a86;stroke-width:1.7;fill:none}.ext{stroke:#235a86;stroke-width:1.2}.center{stroke:#9aa6b2;stroke-dasharray:8 6;stroke-width:1}</style>',
'<text x="70" y="55" class="title">PUI89 AI HOME REV X1 — PROVISIONAL ENVELOPE REFERENCE</text>',
'<text x="70" y="88" class="sub">OWNER TARGET ONLY · NOT VALIDATED · NOT A MANUFACTURING DRAWING · DO NOT SCALE</text>',
]
def rect(x,y,w,h):
    parts.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" class="edge"/>')
def line(x1,y1,x2,y2,cls="dimline"):
    parts.append(f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" class="{cls}"/>')
def txt(x,y,t,cls="dim",anchor="middle"):
    parts.append(f'<text x="{x}" y="{y}" text-anchor="{anchor}" class="{cls}">{escape(str(t))}</text>')
def dim_h(x1,x2,y,refy,label):
    line(x1,refy,x1,y+7,"ext"); line(x2,refy,x2,y+7,"ext"); line(x1,y,x2,y)
    line(x1,y,x1+9,y-4); line(x1,y,x1+9,y+4); line(x2,y,x2-9,y-4); line(x2,y,x2-9,y+4)
    txt((x1+x2)/2,y-10,label)
def dim_v(y1,y2,x,refx,label):
    line(refx,y1,x-7,y1,"ext"); line(refx,y2,x-7,y2,"ext"); line(x,y1,x,y2)
    line(x,y1,x-4,y1+9); line(x,y1,x+4,y1+9); line(x,y2,x-4,y2-9); line(x,y2,x+4,y2-9)
    txt(x-12,(y1+y2)/2,label,"dim","end")
fx,fy=110,175
rect(fx,fy,W,H); line(fx+W/2,fy-25,fx+W/2,fy+H+25,"center")
txt(fx+W/2,145,"FRONT VIEW","view"); dim_h(fx,fx+W,fy+H+48,fy+H,"270 mm")
dim_v(fy,fy+H,fx-48,fx,"304 mm")
sx,sy=690,175
rect(sx,sy,D,H); line(sx+D/2,sy-25,sx+D/2,sy+H+25,"center")
txt(sx+D/2,145,"SIDE VIEW","view"); dim_h(sx,sx+D,sy+H+48,sy+H,"320 mm")
dim_v(sy,sy+H,sx+D+48,sx+D,"304 mm")
tx,ty=110,760
rect(tx,ty,W,D); line(tx+W/2,ty-20,tx+W/2,ty+D+20,"center"); line(tx-20,ty+D/2,tx+W+20,ty+D/2,"center")
txt(tx+W/2,620,"TOP VIEW","view"); dim_h(tx,tx+W,ty+D+48,ty+D,"270 mm")
dim_v(ty,ty+D,tx-48,tx,"320 mm")
nx,ny=690,690
parts.append(f'<rect x="{nx}" y="{ny}" width="600" height="310" fill="#fbfcfd" stroke="#9aa6b2"/>')
txt(nx+24,ny+38,"CONTROL NOTES","view","start")
notes=[
"1. Units: millimetres. Orthographic reference views only.",
"2. Envelope target: W 270 × D 320 × H 304 mm.",
"3. X/Y centred about global origin; floor datum Z = 0.",
"4. No component fit, clearance, tolerance or service access verified.",
"5. No material, finish, GD&T, fastener or assembly details specified.",
"6. Component MPNs and Non-China origin evidence remain HOLD.",
"7. This drawing does not approve the target envelope for manufacture."
]
for i,n in enumerate(notes): txt(nx+24,ny+78+i*32,n,"note","start")
parts += ['<text x="70" y="1140" class="sub">DOCUMENT CLASS: REFERENCE ONLY / REV X1 / RELEASE: HOLD NOT FOR MANUFACTURE</text>','</svg>']
OUT.write_text("\n".join(parts),encoding="utf-8")
print(OUT)
