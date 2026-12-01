import {boardPropsFromRules, groundPourPropsFromRules, keepoutPropsFromRules} from "./lib/makit-pcb"
import { board, mounting } from './layout'
const positions = [[-7,6],[0,6],[7,6],[-7,-6],[0,-6],[7,-6]]
export default () => <board width={board.width} height={board.height} borderRadius={2} {...boardPropsFromRules()}>
  <connector name="J3" footprint="jlcpcb:C131337" supplierPartNumbers={{jlcpcb:['C131337']}} pinLabels={{pin1:'P5V',pin2:'GND'}} pcbX={0} pcbY={0} connections={{P5V:'net.VBUS',GND:'net.GND'}} />
  {positions.map(([x,y],i)=><>
    <resistor name={`R${i+11}`} resistance="100" footprint="jlcpcb:C17408" supplierPartNumbers={{jlcpcb:['C17408']}} pcbX={x} pcbY={y+(y>0?3:-3)} connections={{pin1:'net.VBUS',pin2:`net.LED${i+1}`}} />
    <led name={`D${i+1}`} color="white" pinLabels={{pin1:["anode","A","pos"],pin2:["cathode","K","neg"]}} footprint="jlcpcb:C51933334" supplierPartNumbers={{jlcpcb:['C51933334']}} pcbX={x} pcbY={y} connections={{pin1:`net.LED${i+1}`,pin2:'net.GND'}} />
  </>)}
  {mounting.map(([x,y],i)=><hole key={i} name={`H${i+1}`} diameter={2.4} pcbX={x} pcbY={y} />)}

  {groundPourPropsFromRules().map(p=><copperpour key={p.name} {...p} />)}
  {keepoutPropsFromRules().map(p=><keepout {...p} />)}
</board>
