from machine import ADC
from time import sleep

pot_pin = 28  # GPIO 28
my_pot = ADC(pot_pin)

# Calculated 16 bit max min value given by my potentiometer
xmax = 65535
xmin = 256

# Voltages we can have
ymax = 3.3
ymin = 0

# slope of y = mx
m = (ymax - ymin) / (xmax - xmin)

while True:
    pot_val = my_pot.read_u16() # u16 means we are reading a 16 bit number 2^16 = 65536
    # (y - y1) = m (x - x1)  y1 = ymin = 0;  x1 = xmin = 256;  x1 = pot_val we getting, now we just need y which is voltage
    voltage = m * (pot_val - xmin)
    print(f"{pot_val} P : {voltage:.1f} V")
    sleep(1)

