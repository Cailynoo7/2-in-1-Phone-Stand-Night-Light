q=part('base').q
# cell: pole
r=param('pole_radius',5)*q
bore=param('pole_wire_bore',5)
h=param('pole_straight_height',221.5)*q
a=param('pole_bend_radius',33)*q
foot_h=param('pole_foot_height',35)*q
foot_r=param('pole_foot_radius',10)*q
vertical=Edge.make_line((0,0,0),(0,0,h))
arc=Edge.make_three_point_arc((0,0,h),(a,0,h+a),(2*a,0,h))
path=Wire([vertical,arc])
s=sweep(Circle(r)-Circle(bore/2),path)
f=Cone(foot_r,r+q,foot_h,align=(Align.CENTER,Align.CENTER,Align.MIN))-Cylinder(bore/2,foot_h,align=(Align.CENTER,Align.CENTER,Align.MIN))
s=s+f
# Hollow locating spigot, with the existing wire bore continuous through it.
locator_d=param('pole_locator_diameter',10)*q
locator_l=param('pole_locator_length',4)*q
locator_clearance=param('pole_locator_diametral_clearance',0.4)
locator_tip=param('pole_locator_tip_chamfer',0.4)*q
assert locator_d-bore>=4
peg=Pos(0,0,(-locator_l+0.5)/2)*Cylinder(locator_d/2,locator_l+0.5)
peg-=Pos(0,0,-locator_l/2)*Cylinder(bore/2,locator_l+2)
peg=chamfer(peg.edges().group_by(Axis.Z)[0],locator_tip)
s=s.fuse(peg)
assert s.is_valid and len(s.solids())==1
# Free integrated printed coupling, outside screwjoint kit size range.
head_thread_d=param('pole_head_thread_diameter',12)
head_thread_pitch=param('pole_head_thread_pitch',1.8)
head_thread_len=param('pole_head_thread_length',5.5)
head_thread_depth=param('pole_head_thread_depth',0.7)
head_thread_gap=param('pole_head_thread_radial_clearance',0.25)
head_thread_start=h-6
head_core_r=head_thread_d/2-head_thread_depth+0.05
core=Pos(2*a,0,h-3.25)*Cylinder(head_core_r,6.5)
head_root=head_thread_d/2-head_thread_depth
head_profile=Plane.XZ*Polygon((head_root-0.1,-0.75),(head_thread_d/2,-0.25),(head_thread_d/2,0.25),(head_root-0.1,0.75),align=None)
head_ridge=sweep(head_profile,Helix(head_thread_pitch,head_thread_len,head_root),is_frenet=True)
head_ridge=head_ridge & Pos(0,0,head_thread_len/2)*Cylinder(head_thread_d/2+1,head_thread_len)
thread=Pos(2*a,0,head_thread_start)*head_ridge
core-=Pos(2*a,0,h-3.25)*Cylinder(bore/2,8)
s=s.fuse(core,*thread.solids())
# Positive shoulder stops the shade at its intended height.
head_stop_r=param('pole_head_stop_radius',8.2)
head_stop_h=param('pole_head_stop_height',1.2)
stop=Pos(2*a,0,h+head_stop_h/2)*(Cylinder(head_stop_r,head_stop_h)-Cylinder(bore/2+0.5,head_stop_h+1))
s=s.fuse(stop)
assert s.is_valid and len(s.solids())==1
s.color=srgb('#AE8BDB')
publish('pole',s,'中空弯曲灯杆',material='pla')