from portcut import port_cut
from screwjoint import make_screw_joint_v1
q=param('form_scale',0.9)
w=param('base_width',220)*q
d=param('base_depth',100)*q
h=param('base_height',18)*q
r=param('base_edge_radius',4)*q
wall=param('base_wall',2.4)*q
floor=param('base_floor',2.4)*q
pcb_w=param('power_board_width',58)
pcb_d=param('power_board_depth',30)
pcb_y=param('power_board_y',28)
pcb_z=param('power_board_bottom',5.8)
pcb_hole_x=param('power_board_hole_x',25)
cavity_top=h-2.8
rear_clearance_y=2*(d/2-1.7-pcb_y)
body=extrude(SlotOverall(w,d),h)
body=fillet(body.edges().group_by(Axis.Z)[-1],r)
body=chamfer(body.edges().group_by(Axis.Z)[0],0.6*q)
body-=Pos(0,0,floor)*extrude(SlotOverall(w-12*q,d-12*q),h)
body-=Pos(0,pcb_y,(floor+cavity_top)/2)*Box(pcb_w+18,rear_clearance_y,cavity_top-floor)
# Standard 9.4 x 3.7 mm Type-C slot; the real connector reaches the outer face.
usb_z=pcb_z+1.6+1.68
body-=port_cut('usb_c',at=(0,d/2,usb_z),facing='+Y',depth=6,recess=0)
lid=Pos(0,0,h)*extrude(SlotOverall(w-10*q,d-10*q),2.5*q)
lid=fillet(lid.edges().group_by(Axis.Z)[-1],q)
for i,x in enumerate([-78*q,78*q]):
 j=make_screw_joint_v1(size='M3',at=Location((x,0,0),(180,0,0)),through=[(body,floor)],seat='surface',engage_depth=7.6,into=lid,material='PLA',label='base_lid_'+str(i))
 body-=j.through_cuts[0]
 lid=lid+j.bosses-j.engage_cuts
 publish('lid_screw_'+str(i),j.hardware,'底盖固定螺丝',role='fastener')
 print(j.bom)
pcb=Pos(0,pcb_y,pcb_z+0.75)*Box(pcb_w,pcb_d,1.7)
for i,x in enumerate([-pcb_hole_x,pcb_hole_x]):
 j=make_screw_joint_v1(size='M2',at=Location((x,pcb_y,pcb_z+1.6)),through=[(pcb,1.7)],seat='surface',engage_depth=3,into=body,material='PLA',label='power_mount_'+str(i))
 body=body+j.bosses-j.engage_cuts
 publish('power_screw_'+str(i),j.hardware,'供电板固定螺丝',role='fastener')
 print(j.bom)
body.color=srgb('#AE8BDB')
publish('base',body,'缩小版标准Type-C底座',material='pla')
