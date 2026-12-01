import {boardPropsFromRules, groundPourPropsFromRules, keepoutPropsFromRules} from './lib/makit-pcb'
import {board,mounting,rotationForOpening} from './layout'
const resistors = [
 ['R1','5.1k','C23186',2.5,3,90,'CC1','GND'],['R2','5.1k','C23186',-2.5,3,90,'CC2','GND'],
 ['R3','10k','C2906982',-12,0,0,'TS_BIAS','GND'],
 ['R4','2.49k','C22908',-14,7,0,'ISET','GND'],
 ['R5','1.87k','C22850',-10,8,0,'ITERM','GND'],
 ['R6','68.1k','C2933251',-16,11,0,'TMR','GND'],
 ['R7','10k','C2906982',-24,-12,0,'SYS','NTC'],
 ['R8','10k','C2906982',-16,-1,0,'SYS','CE'],
 ['R9','100k','C25803',-25,-5,90,'SYS','COLD'],
 ['R10','100k','C25803',-10,-3,90,'SYS','HOT'],
 ['R11','120k','C25808',-25,-9,90,'COLD','GND'],
 ['R12','100k','C25803',-14,-4,90,'SYS','TEMP_OK'],
 ['R13','59k','C23085',-6,-3,0,'HOT','GND'],
 ['R14','100k','C25803',8,4.2,90,'FB','GND'],
 ['R15','3.32k','C22995',-6,0,0,'ILIM','GND'],
 ['R16','732k','C5159703',8,1.2,90,'P5V','FB'],
] as const
const caps = [
 ['C1','100nF','C49678',0,-.5,'VBUS'],['C2','10uF','C17024',-9,10.5,'VBUS'],
 ['C3','10uF','C17024',-14.5,3,'BAT'],['C4','10uF','C17024',-5.5,3,'SYS'],
 ['C5','10uF','C17024',4,-3.5,'SYS'],['C6','22uF','C29277',14,0,'P5V'],
 ['C7','22uF','C29277',14,2.5,'P5V'],['C8','100nF','C49678',-18,-10,'SYS'],
] as const
export default () => <board width={board.width} height={board.height} borderRadius={2} {...boardPropsFromRules()}>
 <connector name="J1" footprint="kicad:Connector_USB/USB_C_Receptacle_GCT_USB4135-GF-A_6P_TopMnt_Horizontal" supplierPartNumbers={{jlcpcb:['C5438410']}} allowOffBoard={true}
  pinLabels={{A5:'CC1',B5:'CC2',A9:'VBUS1',B9:'VBUS2',A12:'GND1',B12:'GND2',pin7:'SH'}}
  pcbX={0} pcbY={13.2475} pcbRotation={rotationForOpening('down','up')}
  connections={{CC1:'net.CC1',CC2:'net.CC2',VBUS1:'net.VBUS',VBUS2:'net.VBUS',GND1:'net.GND',GND2:'net.GND',SH:'net.GND'}} />
 <chip name="U1" footprint="jlcpcb:C54313" supplierPartNumbers={{jlcpcb:['C54313']}} pcbX={-10} pcbY={4} noConnect={['pin7','pin9']}
  pinLabels={{pin1:'TS',pin2:'BAT1',pin3:'BAT2',pin4:'CE',pin5:'EN2',pin6:'EN1',pin7:'PGOOD',pin8:'VSS',pin9:'CHG',pin10:'OUT1',pin11:'OUT2',pin12:'ILIM',pin13:'IN',pin14:'TMR',pin15:'ITERM',pin16:'ISET',pin17:'EP'}}
  connections={{TS:'net.TS_BIAS',BAT1:'net.BAT',BAT2:'net.BAT',CE:'net.CE',EN2:'net.GND',EN1:'net.VBUS',VSS:'net.GND',EP:'net.GND',OUT1:'net.SYS',OUT2:'net.SYS',ILIM:'net.ILIM',IN:'net.VBUS',TMR:'net.TMR',ITERM:'net.ITERM',ISET:'net.ISET'}} />
 <chip name="U2" footprint="jlcpcb:C919459" supplierPartNumbers={{jlcpcb:['C919459']}} pcbX={9} pcbY={-2} pcbRotation={180}
  pinLabels={{pin1:'FB',pin2:'EN',pin3:'VIN',pin4:'GND',pin5:'SW',pin6:'VOUT'}}
  connections={{FB:'net.FB',EN:'net.EN',VIN:'net.SYS',GND:'net.GND',SW:'net.SW',VOUT:'net.P5V'}} />
 <inductor name="L1" inductance="1uH" footprint="jlcpcb:C404500" supplierPartNumbers={{jlcpcb:['C404500']}} pcbX={9} pcbY={-8} pcbRotation={0} connections={{pin1:'net.SYS',pin2:'net.SW'}} />
 <chip name="U3" footprint="jlcpcb:C2760466" supplierPartNumbers={{jlcpcb:['C2760466']}} pcbX={-18} pcbY={-5.5}
  pinLabels={{pin1:'OUTA',pin2:'AM',pin3:'AP',pin4:'GND',pin5:'BP',pin6:'BM',pin7:'OUTB',pin8:'VCC'}}
  connections={{OUTA:'net.TEMP_OK',AM:'net.NTC',AP:'net.COLD',GND:'net.GND',BP:'net.NTC',BM:'net.HOT',OUTB:'net.TEMP_OK',VCC:'net.SYS'}} />
 <chip name="Q1" footprint="jlcpcb:C65189" supplierPartNumbers={{jlcpcb:['C65189']}} pcbX={-14} pcbY={-8}
  pinLabels={{pin1:'G',pin2:'S',pin3:'D'}} connections={{G:'net.TEMP_OK',S:'net.GND',D:'net.CE'}} />
 <connector name="SW1" footprint="jlcpcb:C22355741" supplierPartNumbers={{jlcpcb:['C22355741']}} pcbX={20} pcbY={6}
  pinLabels={{pin1:'ON',pin2:'COMMON',pin3:'OFF'}} connections={{ON:'net.SYS',COMMON:'net.EN',OFF:'net.GND'}} />
 <connector name="J2" footprint="jlcpcb:C173752" supplierPartNumbers={{jlcpcb:['C173752']}} pcbX={-20} pcbY={11} pcbRotation={rotationForOpening('up','left')}
  pinLabels={{pin1:'P5V',pin2:'GND'}} connections={{P5V:'net.P5V',GND:'net.GND'}} />
 <connector name="J4" footprint="jlcpcb:C157929" supplierPartNumbers={{jlcpcb:['C157929']}} pcbX={3} pcbY={-10} pcbRotation={rotationForOpening('down','left')}
  pinLabels={{pin1:'BAT',pin2:'GND',pin3:'NTC'}} connections={{BAT:'net.BAT',GND:'net.GND',NTC:'net.NTC'}} />
 {resistors.map(([name,value,code,x,y,rotation,a,b])=><resistor key={name} name={name} resistance={value} footprint={`jlcpcb:${code}`} supplierPartNumbers={{jlcpcb:[code]}} pcbX={x} pcbY={y} pcbRotation={rotation} connections={{pin1:`net.${a}`,pin2:`net.${b}`}} />)}
 {caps.map(([name,value,code,x,y,net])=><capacitor key={name} name={name} capacitance={value} footprint={`jlcpcb:${code}`} supplierPartNumbers={{jlcpcb:[code]}} pcbX={x} pcbY={y} connections={{pin1:`net.${net}`,pin2:'net.GND'}} />)}
 {mounting.map(([x,y],i)=><hole key={i} name={`H${i+1}`} diameter={2.4} pcbX={x} pcbY={y} />)}
 {groundPourPropsFromRules().map(p=><copperpour key={p.name} {...p} />)}
 {keepoutPropsFromRules().map(p=><keepout key={p.name} {...p} />)}
</board>
