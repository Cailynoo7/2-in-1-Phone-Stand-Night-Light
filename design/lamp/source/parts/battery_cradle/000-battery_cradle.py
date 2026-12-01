plate=param('cradle_plate_thickness',1.2)
rise=param('cradle_strap_underpass',2.2)
pocket_l=param('cradle_pocket_length',64)
pocket_w=param('cradle_pocket_width',40)
wall=param('cradle_wall',2)
wall_h=param('cradle_wall_height',6.8)
strap_slot_l=param('cradle_strap_slot_length',12)
strap_slot_w=param('cradle_strap_slot_width',2)
body=extrude(RectangleRounded(pocket_l+2*wall,pocket_w+2*wall,3),rise+plate+wall_h)
body-=Pos(0,0,rise+plate)*extrude(RectangleRounded(pocket_l,pocket_w,1),wall_h+1)
body=fillet(body.edges().group_by(Axis.Z)[-1],0.6)
# Flat broad underside lands; only a 12 mm bridge spans the strap channel.
body-=Pos(0,0,(rise-0.1)/2)*Box(strap_slot_l,pocket_w+2*wall+4,rise+0.1)
for y in [-19.5,19.5]:
 body-=Pos(0,y,-0.1)*extrude(SlotOverall(strap_slot_l,strap_slot_w),rise+plate+1.2)
body-=Pos(-33,0,6)*Box(6,14,10)
assert body.is_valid and len(body.solids())==1
body.color=srgb('#D9BDDD')
publish('battery_cradle',body,'电池圆角绑带托架',material='petg')
