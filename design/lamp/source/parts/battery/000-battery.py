# FLY.553759.1500 complete protected pack, supplier drawing page4; no vendor STEP supplied.
allowance=param('battery_reference_extra_thickness',0)
pack_length=61.5
pack_width=37
pack_thickness=5.5
s=extrude(RectangleRounded(pack_length,pack_width,1.8),pack_thickness+allowance)
s=fillet(s.edges().filter_by(Axis.Z,reverse=True),0.5)
s.color=srgb('#B6BBC6')
publish('battery_pack',s,'1500mAh保护电池参考体',material='aluminum',role='reference')
