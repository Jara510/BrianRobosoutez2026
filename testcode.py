from lib import *


p = pilot_init(150)
gyro.set_zero_point()
gyro.wait_until_ready()
gyro.angle()
p.turn(0, 170)
p.hold()
think_angle = 180
sleep(0.5)
r_angle = gyro.angle()
print(r_angle)
correct_angle = think_angle - r_angle
p.turn(0, correct_angle, 30)
sleep(0.5)
print(gyro.angle())
p.arc(500, timeout_ms=0)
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