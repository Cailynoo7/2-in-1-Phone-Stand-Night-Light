b=part('base')
q=b.q
t=param('deck_thickness',2.5)*q
s=Pos(0,0,-b.h)*b.lid
bench=part('bench')
socket_floor=param('deck_locator_floor',2)*q
boss_h=bench.locator_depth+socket_floor-t
for x,y in bench.locator_deck_xy:
 s+=Pos(x,y,(-boss_h+0.5)/2)*Cylinder(bench.locator_boss_d/2,boss_h+0.5)
for x,y in bench.locator_deck_xy:
 s-=Pos(x,y,t-bench.locator_depth/2+0.05)*Cylinder((bench.locator_d+bench.locator_clearance)/2,bench.locator_depth+0.1)
pole=part('pole')
pole_boss_drop=param('deck_pole_socket_drop',4)*q
pole_socket_d=pole.locator_d+pole.locator_clearance
s+=Pos(-72*q,7*q,(-pole_boss_drop+0.5)/2)*Cylinder((pole_socket_d+4)/2,pole_boss_drop+0.5)
s-=Pos(-72*q,7*q,(t-pole_boss_drop)/2)*Cylinder(pole_socket_d/2,t+pole_boss_drop+2)
switch_x=param('switch_x',20)
switch_y=param('switch_y',34)
switch_slot_l=param('switch_slot_length',10)
switch_slot_w=param('switch_slot_width',5.5)
s-=Pos(switch_x,switch_y,-1)*extrude(SlotOverall(switch_slot_l,switch_slot_w),t+2)
assert s.is_valid and len(s.solids())==1
s.color=srgb('#F4AAC5')
publish('deck',s,'缩小版连续圆角台面',material='pla')
