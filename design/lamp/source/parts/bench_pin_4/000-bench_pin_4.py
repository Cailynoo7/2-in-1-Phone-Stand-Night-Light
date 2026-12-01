# cell: bench_pin_4
r=param('cap_radius',1.7)
stem=param('stem_radius',1.05)
l=param('stem_length',2)
s=(Sphere(r)&Pos(0,0,r/2)*Box(2*r+1,2*r+1,r))+Pos(0,0,-l/2)*Cylinder(stem,l)
s=scale(s,by=part('base').q)
s.color=srgb('#AE8BDB')
publish('bench_pin_4',s,'靠背紫色圆头销',material='pla')