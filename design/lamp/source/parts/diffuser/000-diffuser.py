q=part('shade').q
r=param('diffuser_radius',21.8)*q
h=param('diffuser_depth',22)*q
t=param('diffuser_wall',1.2)
s=(Sphere(r) & Pos(0,0,-h/2)*Box(2*r+2,2*r+2,h))-Sphere(r-t)
# Matching hollow male neck, fused into the diffuser rim.
sh=part('shade')
neck_inner=param('diffuser_neck_inner_radius',18.2)*q
neck_h=param('diffuser_neck_height',5.5)*q
shoulder_h=param('diffuser_thread_shoulder_thickness',1.2)
core_r=sh.lower_thread_d/2-sh.lower_depth+0.05
neck=Pos(0,0,neck_h/2)*Cylinder(core_r,neck_h)
shoulder=Pos(0,0,0.2*q-shoulder_h/2)*Cylinder(r,shoulder_h)
male=Pos(0,0,0.2*q)*sh.lower_male_template
s=s.fuse(neck,shoulder,*male.solids())
s-=Pos(0,0,2)*Cylinder(neck_inner,9)
assert s.is_valid and len(s.solids())==1
s.color=srgb('#FFF3CF')
publish('diffuser',s,'乳白柔光罩',material='petg')
