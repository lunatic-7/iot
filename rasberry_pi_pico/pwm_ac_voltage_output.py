from machine import Pin, PWM
from time import sleep

out_port = 16
analog_out = PWM(Pin(out_port))
analog_out.freq(1000)
analog_out.duty_u16(0)

# Voltages we can have
xmax = 3.3
xmin = 0

# Calculated 16 bit max min value given by my potentiometer

ymax = 65535
ymin = 0

# slope of y = mx
m = (ymax - ymin) / (xmax - xmin)

while True:
    my_volt = float(input("Enter you voltage: "))
    # Converting volt to 0 to 65535 (16 bit value)
    pwmVal = m * my_volt
    analog_out.duty_u16(int(pwmVal))
    sleep(0.1)

