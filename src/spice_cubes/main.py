from build123d import Box, export_stl, offset, Axis, Align, Pos, Part
#from ocp_viewer import show

def main() -> None:
    width, length, height = 48, 48, 38
    wall = 1
    side_lip = 8
    bottom_lip = 12
    count = 5
    spacing = length-wall
    back_extra = 1
    
    box = Box(length, width, height)
    top = box.faces().sort_by(Axis.Z)[-1]
    part = offset(box, amount=-wall, openings=top)
    
    cutter = Box(
        length - 2*side_lip,
        wall,
        height -bottom_lip,
        align=(Align.CENTER, Align.MIN, Align.MIN)
    )
    
    part -= Pos(0, -width/2, -height/2 +bottom_lip) *cutter
    
    extra = Box(
        length,
        back_extra,
        height,
        align=(Align.CENTER, Align.MIN, Align.CENTER)
    )
    
    part += Pos(0, width/2, 0) *extra
    
    # creates 5 boxes
    boxes = [Pos(i * spacing, 0, 0) * part for i in range(count)]
    row = Part() + boxes
    
    #show(part)
    #show(row)
    
    export_stl(part, "cube-spice.stl")
    export_stl(row, "cube-spices.stl")

