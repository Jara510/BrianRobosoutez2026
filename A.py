from lib import *



p = pilot_init(300)

turn_el_speed(100, 5)
p.travel(-0.05, rot_to_mm(1.5))
turn_el_speed(250, -60)
p.travel(-0.2, rot_to_mm(2))
p.travel(0.025, rot_to_mm(0.9))
turn_el_speed(350, 40)
p.travel(0.19, rot_to_mm(0.33))
p.travel(-0.01, rot_to_mm(1.5))
p.travel(-0.3, rot_to_mm(2.7))
turn_el_speed(250, 14)
p.forward(rot_to_mm(0.5))
