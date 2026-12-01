# cell: sign_insert
w=param('insert_width',28.5)
h=param('insert_height',58.5)
t=param('insert_thickness',1.2)
s=extrude(RectangleRounded(w,h,4.5),t)
s=scale(s,by=part('base').q)
s.color=srgb('#FFF1D4')
publish('sign_insert',s,'奶油色站牌面板',material='pla')