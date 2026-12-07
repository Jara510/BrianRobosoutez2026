from lib import *

"""
p = pilot_init(150)
gyro.set_zero_point()
gyro.wait_until_ready()
gyro.angle()
p.turn(0, 180)
p.hold()
think_angle = p.heading_angle_deg()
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
gyro.angle()
p.arc(0, timeout_ms=0)
while gyro.angle() < 170:
    sleep(0.01)
p.brake()
sleep(.1)
print(gyro.angle())