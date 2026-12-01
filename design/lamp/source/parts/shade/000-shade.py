q=param('lamp_head_scale',0.9)
from screwjoint import make_screw_joint_v1
r=param('shade_radius',25)*q
h=param('shade_height',20)*q
wall=param('shade_wall',2.4)
outer=loft([Circle(r),Pos(0,0,h*0.5)*Circle(r*0.82),Pos(0,0,h)*Circle(7)])
inner=loft([Pos(0,0,-0.1)*Circle(r-wall),Pos(0,0,h*0.45)*Circle(r*0.82-wall+0.6),Pos(0,0,h-wall)*Circle(5)])
s=outer-inner
s=fillet(s.edges().group_by(Axis.Z)[0],0.8)
# Free integrated lamp couplings; no separate metal screws.
p=part('pole')
head_socket_outer=param('shade_head_socket_outer_radius',8.6)
head_start=h-6
s+=Pos(0,0,h-3.25)*Cylinder(head_socket_outer,6.5)
head_bore_r=p.head_thread_d/2-p.head_thread_depth+p.head_thread_gap
s-=Pos(0,0,h-3.5)*Cylinder(head_bore_r,9)
# Continue the female helix through both mouths, so it can be unscrewed.
head_root=p.head_thread_d/2-p.head_thread_depth
head_profile=Plane.XZ*Polygon((head_root-0.1,-0.75),(p.head_thread_d/2,-0.25),(p.head_thread_d/2,0.25),(head_root-0.1,0.75),align=None)
head_tool_len=p.head_thread_len+2*p.head_thread_pitch
head_template=Pos(0,0,head_start-p.head_thread_pitch)*sweep(head_profile,Helix(p.head_thread_pitch,head_tool_len,head_root),is_frenet=True)
head_scale=(p.head_thread_d/2+p.head_thread_gap)/(p.head_thread_d/2)
head_cutter=scale(head_template,by=(head_scale,head_scale,1))
head_cutters=[Pos(0,0,dz)*head_cutter for dz in [-0.2,0,0.2]]
head_tool=Pos(0,0,h-3.5)*Cylinder(head_bore_r,12)
head_tool=head_tool.fuse(*head_cutters)
s=s.cut(head_tool)
lower_thread_d=param('shade_lower_thread_diameter',42)*q
lower_pitch=param('shade_lower_thread_pitch',2.2)
lower_length=param('shade_lower_thread_length',4.5)*q
lower_depth=param('shade_lower_thread_depth',0.7)
lower_gap=param('shade_lower_thread_radial_clearance',0.25)
lower_start=param('shade_lower_thread_start',0.3)*q
lower_bore_r=lower_thread_d/2-lower_depth+lower_gap
# Thicken the hidden lower rim before cutting the full female thread.
s+=outer & Pos(0,0,2.75*q)*Cylinder(r,5.5*q)
# A straight socket clears the male neck above the helical section.
s-=Pos(0,0,2.7*q)*Cylinder(lower_bore_r,5.6*q)
lower_root=lower_thread_d/2-lower_depth
lower_profile=Plane.XZ*Polygon((lower_root-0.1,-0.75),(lower_thread_d/2,-0.25),(lower_thread_d/2,0.25),(lower_root-0.1,0.75),align=None)
lower_ridge=sweep(lower_profile,Helix(lower_pitch,lower_length,lower_root),is_frenet=True)
lower_ridge=lower_ridge & Pos(0,0,lower_length/2)*Cylinder(lower_thread_d/2+1,lower_length)
lower_male_template=Pos(0,0,lower_start)*lower_ridge
lower_scale=(lower_thread_d/2+lower_gap)/(lower_thread_d/2)
lower_tool_template=Pos(0,0,lower_start-lower_pitch)*sweep(lower_profile,Helix(lower_pitch,lower_length+lower_pitch,lower_root),is_frenet=True)
lower_cutter=scale(lower_tool_template,by=(lower_scale,lower_scale,1))
lower_cutters=[Pos(0,0,dz)*lower_cutter for dz in [-0.2,0,0.2]]
lower_tool=Pos(0,0,2.7*q)*Cylinder(lower_bore_r,8*q)
lower_tool=lower_tool.fuse(*lower_cutters)
s=s.cut(lower_tool)
pcb_z=8.25-(20-h)
pcb=Pos(0,0,pcb_z)*Box(28,22,1.6)
for i,x in enumerate([-11,11]):
 j=make_screw_joint_v1(size='M2',at=Location((x,0,pcb_z-0.8),(180,0,0)),through=[(pcb,1.6)],seat='surface',engage_depth=3,into=s,material='PLA',label='led_mount_'+str(i))
 s=s+j.bosses-j.engage_cuts
 publish('led_screw_'+str(i),Pos(-5.4,6.3,217.8-h)*j.hardware,'灯板固定螺丝',role='fastener')
 print(j.bom)
s.color=srgb('#F4AAC5')
publish('shade',s,'带安装柱灯罩',material='pla')