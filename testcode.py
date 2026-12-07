from lib import *


p = pilot_init(150)
gyro.set_zero_point()
gyro.wait_until_ready()
gyro.angle()
p.turn(0, 180, return_earlier_for_movement_chaining=False)
p.hold()
sleep(0.5)
print(gyro.angle())
