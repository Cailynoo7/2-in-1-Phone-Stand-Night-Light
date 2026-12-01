# cell: route_graphic
w=param('route_width',20)
h=param('route_height',44)
t=param('route_thickness',0.8)
line_w=param('route_line_width',1.4)
s=Pos(-w/2+2,0)*extrude(RectangleRounded(line_w,h,0.65),t)
for y in [-h/2+3,0,h/2-3]:
 s+=Pos(0,y)*extrude(SlotOverall(w,2.4),t)
 s+=Pos(-w/2+2,y)*extrude(Circle(2.2),t)
s=scale(s,by=part('base').q)
s.color=srgb('#AE8BDB')
publish('route_graphic',s,'紫色简化公交线路图',material='pla')