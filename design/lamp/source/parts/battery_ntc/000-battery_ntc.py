extra=param('ntc_reference_extra_diameter',0)
r=(3+extra)/2
length=7.5
s=Rot(0,90,0)*Cylinder(r,length-2*r)
s+=Pos((length-2*r)/2,0,0)*Sphere(r)
s+=Pos(-(length-2*r)/2,0,0)*Sphere(r)
s.color=srgb('#29272C')
publish('battery_ntc',s,'电池贴面温度探头',material='resin',role='reference')
