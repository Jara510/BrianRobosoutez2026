from lib import *

speed = 250
p = pilot_init(speed)
gyro.set_zero_point()
gyro.wait_until_ready()
gyro.angle()

turn_el_speed(200, 125)
sleep(0.25)
p.forward(75)
p.turn(-325, 90)
turn_el_speed(-200, 900)
sleep(0.5)
realangl = gyro.angle()
print(realangl)
p.forward(300)