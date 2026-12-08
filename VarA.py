from lib import *

speed = 250
p = pilot_init(speed)
gyro.set_zero_point()
gyro.wait_until_ready()
gyro.angle()

turn_el_speed(200, 25)
sleep(0.25)
p.forward(75)
turn_el_speed(200, -120)
p.turn(-325, 85)
sleep(0.5)
realangl = gyro.angle()
print(realangl)
p.travel(300, timeout_ms=500) 
turn_el_speed(300, 130)
p.wait_until_done()