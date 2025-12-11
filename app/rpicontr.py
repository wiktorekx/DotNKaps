import gpiozero
heater = False
fan_motor_speed = 0
servo_angle = 90

heater_pin = gpiozero.LED(17)
fan_motor_pin = gpiozero.PWMOutputDevice(15, frequency=100)
servo_pin = gpiozero.Servo(18)

def init_peripheries():
    setHeater(heater)
    setFanMotorSpeed(fan_motor_speed)
    setServoAngle(servo_angle)

def setHeater(value):
    if not isinstance(value, bool):
        return
    global heater
    heater = value
    heater_pin.value = value

def setFanMotorSpeed(value):
    if not isinstance(value, int):
        return
    global fan_motor_speed
    fan_motor_speed = value
    fan_motor_pin.value = value / 100

def setServoAngle(value):
    if not isinstance(value, int):
        return
    global servo_angle
    servo_angle = value
    servo_pin.value = (value / 90) - 1
