from lib import *


p = pilot_init(150)
gyro.set_zero_point()
gyro.wait_until_ready()
gyro.angle()
think_angle = p.turn(0, 180, return_earlier_for_movement_chaining=False)
p.hold()
sleep(0.5)
r_angle = print(gyro.angle())
correct_angle = think_angle - r_angle
p.turn(0, correct_angle, return_earlier_for_movement_chaining=False)