q=part('base').q
# cell: sign
w=param('sign_width',38)*q
h=param('sign_height',68)*q
d=param('sign_depth',12)*q
r=param('sign_corner_radius',8)*q
frame=extrude(RectangleRounded(w,h,r),d)
frame=fillet(frame.edges().group_by(Axis.Z)[-1],2*q)
frame-=Pos(0,0,d-3*q)*extrude(RectangleRounded(w-9*q,h-9*q,r-3*q),4*q)
# Free compliant C clips for the 10 mm lamp pole.
from math import sin,cos,radians
pole_d=2*part('pole').r
clip_grip=param('sign_clip_diametral_grip',0.1)
clip_wall=param('sign_clip_wall',1.4)*q
clip_wrap=param('sign_clip_wrap_angle',240)
clip_band=param('sign_clip_band_height',7)*q
clip_spacing=param('sign_clip_center_spacing',17)*q
clip_tip_r=param('sign_clip_tip_radius',0.6)*q
clip_axis_z=param('sign_clip_axis_offset',-5)*q
inner_r=(pole_d-clip_grip)/2
outer_r=inner_r+clip_wall
half_open=radians((360-clip_wrap)/2)
reach=outer_r*4
opening=Polygon((0,0),(-reach*sin(half_open),-reach*cos(half_open)),(reach*sin(half_open),-reach*cos(half_open)),align=None)
outline=(Circle(outer_r)-Circle(inner_r))-opening
band=Pos(0,0,clip_axis_z)*extrude(Plane.XZ*outline,clip_band/2,both=True)
tips=[e for e in band.edges().filter_by(Axis.Y) if e.center().Z<clip_axis_z-0.1]
assert len(tips)==4
band=fillet(tips,clip_tip_r)
for y in [-clip_spacing/2,clip_spacing/2]:
 frame=frame.fuse(Pos(0,y,0)*band)
assert frame.is_valid and len(frame.solids())==1
fit('sign','pole',kind='compliant',budget_mm=clip_grip,reason='PETG C clips intentionally grip the 9 mm pole with 0.1 mm diametral interference')
frame.color=srgb('#F4AAC5')
publish('sign',frame,'双卡环抱杆站牌',material='petg')