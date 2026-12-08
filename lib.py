import brian
import brian.motors as motors
import brian.sensors as sensors
from brian.motors import MotorPort
from brian.sensors import SensorPort
import brian.pilot as pilot
from time import sleep
import math

left = motors.EV3LargeMotor(MotorPort.A)
right = motors.EV3LargeMotor(MotorPort.D)
el = motors.EV3MediumMotor(MotorPort.B)
color = sensors.EV3.ColorSensorEV3(SensorPort.S3)
gyro = sensors.EV3.GyroSensorEV3(SensorPort.S2)

def drive(speed: int, lPercent: float, rPercent: float) -> None:
    """Drives forward at speed *speed*, multiplied by the specified percentage for each wheel."""
    left.run_at_speed(speed * lPercent / -100)
    right.run_at_speed(speed * rPercent / -100)
def stop() -> None:
    """Brakes both motors."""
    left.brake()
    right.brake()
def pilot_init(speed: int) -> pilot.Pilot:
    """Returns an initialized pilot object with default speed set to *speed*."""
    p = pilot.Pilot(left, right, 104, 55.5, left_motor_reversed=True, right_motor_reversed=True)
    p.set_speed(speed)
    #p.set_acceleration(speed * 1.5)
    return p
def turn_el_speed(speed: int, deg: int) -> motors.EndReason:
    """Turns the el by *deg* degrees at speed *speed*."""
    return el.rotate(-3 * deg, speed, 0)
def turn_el_time(time: float, deg: int) -> motors.EndReason:
    """Turns the el by *deg* degrees so that it takes *time* seconds."""
    return el.rotate(-3 * deg, abs(int(3 * deg / time)), 0)
def turn_deg(p: pilot.Pilot, deg: int) -> None:
    """"""
    p.turn(0, deg - (deg / 18), turn_rate=80 + abs(deg) / 2)
    p.hold()
def deg_to_mm(deg: float) -> float:
    return rot_to_mm(deg / 360)
def rot_to_mm(rot: float) -> float:
    return rot * (math.pi * 55.5)
