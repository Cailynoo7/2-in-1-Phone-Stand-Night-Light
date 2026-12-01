# cell: bench
from math import tan, radians
length=param('bench_length',135)
depth=param('bench_seat_depth',38)
seat_h=param('bench_seat_height',39)
slat_t=param('bench_slat_thickness',7)
back_h=param('bench_back_height',45)
leg_r=param('bench_leg_radius',5)
span=param('bench_leg_span',105)
seat_t=param('bench_cushion_thickness',9)
lean=param('bench_back_lean',8)
pin_d=param('bench_detail_hole',2.6)
pitch=param('bench_seat_bar_pitch',17)
extension=2*(pitch-depth/3)
def side_y(v):
 return v-extension/2*(1-v/15)
def rounded_box(x,y,z,r):
 return fillet(Box(x,y,z).edges(),r)
pieces=[]
for y in [depth/3-2*pitch,depth/3-pitch,depth/3]:
 q=Pos(0,y,seat_h)*rounded_box(length,depth/3-1.0,seat_t,4)
 pieces.append(q)
# Exact circular section swept along tangent vertical lines and a semicircle.
arch_rise=param('bench_arch_rise',31)
arch_bottom=param('bench_arch_bottom',2)
foot_blend=param('bench_foot_blend_radius',0.8)
front=side_y(-15)
rear=side_y(15)
bend_r=(rear-front)/2
bend_z=arch_bottom+arch_rise-bend_r
assert bend_z>arch_bottom
arch_path=Wire([
 Edge.make_line((0,front,arch_bottom),(0,front,bend_z)),
 Edge.make_three_point_arc((0,front,bend_z),(0,(front+rear)/2,bend_z+bend_r),(0,rear,bend_z)),
 Edge.make_line((0,rear,bend_z),(0,rear,arch_bottom))])
arch=sweep(Plane(origin=(0,front,arch_bottom),z_dir=(0,0,1))*Circle(leg_r),arch_path)
foot_x=param('bench_foot_half_length',8.5)
foot_y=param('bench_foot_half_depth',7.5)
feet=[Pos(0,y,0)*fillet(extrude(Ellipse(foot_x,foot_y),4).edges().group_by(Axis.Z)[-1],1.5) for y in [front,rear]]
leg_unit=arch.fuse(*feet)
root_edges=[e for e in leg_unit.edges() if e.geom_type==GeomType.CIRCLE and e.bounding_box().min.Z>3.8 and e.bounding_box().max.Z<4.1]
assert len(root_edges)>0
leg_unit=fillet(root_edges,foot_blend)
assert leg_unit.is_valid and len(leg_unit.solids())==1
for x in [-span/2,span/2]:
 pieces.append(Pos(x,0,0)*leg_unit)
 pieces.append(Pos(x,-extension/2,seat_h-5)*rounded_box(2*leg_r+2,depth+extension,7,2.5))
 pieces.append(Pos(x,depth/3,seat_h-2)*Rot(-lean,0,0)*extrude(RectangleRounded(8,7,2),back_h+3))
for z in [seat_h+12,seat_h+27,seat_h+42]:
 y=depth/3+(z-seat_h)*tan(radians(lean))-2
 pieces.append(Pos(0,y,z)*Rot(-lean,0,0)*rounded_box(length,8,12,3.8))
# Freeform printed locating joint; clearance fit, glue after trial assembly.
locator_d=param('bench_locator_diameter',4)
locator_l=param('bench_locator_length',4)
locator_clearance=param('bench_locator_diametral_clearance',0.4)
locator_tip=param('bench_locator_tip_chamfer',0.4)
locator_depth=locator_l+0.5
locator_boss_d=locator_d+locator_clearance+4
locator_points=[(x,y) for x in [-span/2,span/2] for y in [front,rear]]
locator_deck_xy=[(x+25,y) for x,y in locator_points]
for x,y in locator_points:
 pin=Pos(x,y,(-locator_l+0.5)/2)*Cylinder(locator_d/2,locator_l+0.5)
 pin=chamfer(pin.edges().group_by(Axis.Z)[0],locator_tip)
 pieces.append(pin)
s=pieces[0].fuse(*pieces[1:])
for z in [seat_h+12,seat_h+27,seat_h+42]:
 y=depth/3+(z-seat_h)*tan(radians(lean))-2
 for x in [-span/2,span/2]:
  s-=Pos(x,y-3.96,z+0.55)*Rot(90-lean,0,0)*Cylinder(pin_d/2,5)
assert len(s.solids())==1
assert s.is_valid
for x in [-span/2,span/2]:
 probe=s & (Pos(x,0,15)*Box(16,70,26))
 assert sum(v.volume for v in probe.solids())>4000
q=part('base').q
s=scale(s,by=q)
locator_deck_xy=[((x+25)*q,y*q) for x,y in locator_points]
locator_d*=q
locator_l*=q
locator_clearance*=q
locator_depth*=q
locator_boss_d*=q
assert s.is_valid and len(s.solids())==1
s.color=srgb('#FFDA89')
publish('bench',s,'圆滑拱脚长椅',material='pla')