#!/usr/bin/env python3
"""Section sketch of the dig from numbers.json. Made in code with Claude.  python3 -I section.py"""
import json
n=json.load(open('numbers.json'))['p05_p50_p95']
wall=n['wall']; boat=n['boat']
S=34; W,Hh=1000,640; street_y=190; floor_y=street_y+wall[1]*S
ink='#2b2a33'; mute='#6f6d68'; soil='#d9cfbf'; band='#b9c7d6'; acc='#b4572e'
def t(x,y,s,size=13,fill=ink,anchor='start',w='400'): return f'<text x="{x}" y="{y}" font-family="Inter, Helvetica, Arial, sans-serif" font-size="{size}" fill="{fill}" text-anchor="{anchor}" font-weight="{w}">{s}</text>'
o=[f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {Hh}" role="img" aria-label="Section sketch of the dig: street, shored wall, pit floor, bulldozer and boat, with the measured ranges">',f'<rect width="{W}" height="{Hh}" fill="#fbfaf7"/>']
far_x=800; near_x=150
y5=street_y+wall[0]*S; y95=street_y+wall[2]*S
o.append(f'<path d="M0 {street_y} L{near_x} {street_y} L{near_x+90} {floor_y} L{far_x} {floor_y} L{far_x} {street_y} L{W} {street_y} L{W} {y95+50} L0 {y95+50} Z" fill="{soil}" stroke="{ink}" stroke-width="1.2"/>')
o.append(f'<rect x="{near_x+90}" y="{y5}" width="{far_x-near_x-90}" height="{y95-y5}" fill="{band}" opacity="0.6"/>')
o.append(f'<line x1="{near_x+90}" y1="{floor_y}" x2="{far_x}" y2="{floor_y}" stroke="{ink}" stroke-width="1.2"/>')
for k in range(1,int(wall[1]/0.6)):
    y=street_y+k*0.6*S; o.append(f'<line x1="{far_x-7}" y1="{y}" x2="{far_x}" y2="{y}" stroke="{mute}" stroke-width="0.8"/>')
o.append(f'<line x1="{far_x-7}" y1="{street_y}" x2="{far_x-7}" y2="{floor_y}" stroke="{ink}" stroke-width="1.2"/>')
cx0=near_x-40; cam_y=street_y-1.7*S
o.append(f'<circle cx="{cx0}" cy="{cam_y}" r="5" fill="{acc}"/><line x1="{cx0}" y1="{cam_y+5}" x2="{cx0}" y2="{street_y}" stroke="{acc}" stroke-width="2"/>')
o.append(t(cx0+12,cam_y-10,'camera, at about eye height above the street',12,acc))
o.append(f'<line x1="{cx0}" y1="{cam_y}" x2="{far_x-7}" y2="{street_y}" stroke="{acc}" stroke-width="0.7" stroke-dasharray="4 4"/>')
o.append(f'<line x1="{cx0}" y1="{cam_y}" x2="540" y2="{floor_y}" stroke="{acc}" stroke-width="0.7" stroke-dasharray="4 4"/>')
dx=590; dh=3.05*S; dl=4.7*S
o.append(f'<rect x="{dx}" y="{floor_y-dh*0.55}" width="{dl}" height="{dh*0.55}" fill="#e3b53c" stroke="{ink}" stroke-width="1"/>')
o.append(f'<path d="M{dx+dl*0.45} {floor_y-dh*0.55} V{floor_y-dh} H{dx+dl*0.95} V{floor_y-dh*0.55}" fill="none" stroke="{ink}" stroke-width="1.6"/>')
o.append(t(dx+dl/2,floor_y-dh-10,'bulldozer, about 3 m to its canopy',12,ink,'middle'))
bx=285; bl=boat[1]*S*0.5
o.append(f'<path d="M{bx} {floor_y-4} Q{bx+bl/2} {floor_y+14} {bx+bl} {floor_y-4}" fill="#8a6a4a" stroke="{ink}" stroke-width="1"/>')
o.append(t(bx+bl/2,floor_y-34,f'boat timbers, about {boat[1]:.0f} m ({n["boat_ft"][1]:.0f} ft) showing',12,ink,'middle'))
o.append(t(bx+bl/2,floor_y-18,f'range {boat[0]:.0f} to {boat[2]:.0f} m; drawn here at half length',11,mute,'middle'))
xd=far_x+26
o.append(f'<line x1="{xd}" y1="{street_y}" x2="{xd}" y2="{floor_y}" stroke="{ink}" stroke-width="1"/>')
for y in (street_y,floor_y): o.append(f'<line x1="{xd-5}" y1="{y}" x2="{xd+5}" y2="{y}" stroke="{ink}" stroke-width="1"/>')
ym=(street_y+floor_y)/2
o.append(t(xd+10,ym-4,f'about {wall[1]:.0f} m ({n["wall_ft"][1]:.0f} ft)',13,ink,'start','600'))
o.append(t(xd+10,ym+13,f'range {wall[0]:.1f} to {wall[2]:.1f} m',11,mute)); o.append(t(xd+10,ym+28,f'({n["wall_ft"][0]:.0f} to {n["wall_ft"][2]:.0f} ft)',11,mute))
o.append(t(far_x+50,street_y-10,'street, 1983',12,mute))
o.append(t(20,30,'The dig in section, from one photograph',17,ink,'start','600'))
o.append(t(20,52,'Not a survey. The blue band is the range for the pit floor below the far street.',12,mute))
o.append(t(20,70,'Heights are to scale. Lengths along the pit are not.',12,mute))
o.append(t(20,Hh-16,'Source: measurements in analysis.py from a family photograph (print dated October 1983). Drawn in code with Claude.',11,mute))
o.append('</svg>')
open('section.svg','w').write('\n'.join(o))
