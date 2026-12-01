q=part('base').q
head_l=param('switch_cap_length',13)*q
head_w=param('switch_cap_width',7.5)*q
head_t=param('switch_cap_head_thickness',2.5)*q
waist=param('switch_cap_waist',4.4)
socket=param('switch_cap_socket',1.45)
socket_w=param('switch_cap_socket_width',1.65)
socket_depth=param('switch_cap_socket_depth',2.5)
stem_h=param('switch_cap_stem_height',6.05)
# Install from above after the deck; a light one-axis interference holds the cap on the actuator.
s=extrude(RectangleRounded(waist,waist,0.6),stem_h)
s+=Pos(0,0,stem_h)*extrude(SlotOverall(head_l,head_w),head_t)
s=fillet(s.edges().group_by(Axis.Z)[-1],0.7*q)
s-=Pos(0,0,-0.1)*extrude(Rectangle(socket,socket_w),socket_depth+0.1)
assert s.is_valid and len(s.solids())==1
s.color=srgb('#AE8BDB')
publish('switch_cap',s,'可拔式圆角开关帽',material='petg')
fit('switch_cap','power_pcb',kind='press_fit',budget_mm=0.1,reason='PETG socket 1.45 x 1.65 mm lightly grips the 1.5 mm switch actuator in X only; 0.05 mm total interference. Calibrate this small cap before fitting; never force the switch.')
