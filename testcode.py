from lib import *


p = pilot_init(150)
gyro.set_zero_point()
gyro.wait_until_ready()
gyro.angle()
turn_deg(p, 90)
sleep(0.5)
print(gyro.angle())

"""

p = pilot_init(150)
gyro.set_zero_point()
gyro.wait_until_ready()
gyro.angle_and_speed()
p.arc(0, timeout_ms=0)
while gyro.angle_and_speed()[0] < 170:
    sleep(0.01)
p.brake()
sleep(.3)
print(gyro.angle_and_speed())
"""