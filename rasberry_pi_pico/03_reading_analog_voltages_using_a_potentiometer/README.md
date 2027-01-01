## Objective
To Get Varibale voltage from potentiometer and read its input using rasberry pi pico with ADC pin

## Components Used
- Rasberry Pi Pico
- Breadboard
- Potentiometer
- Jumper Wires

## Circuit
![ADC Potentiometer Circuit](images/circuit.jpeg)

- We have used pin no. 36 as it is 3.3V output pin to supply voltage to potentiometer, connected one leg (right/left) of potentiometer with it
- Then other (left/right) leg with ground
- And main part middle leg which gives analog output connected with GPIO28 which ADC2 pin as well, it takes continuous analog voltage and convert it to digital number input
- read.u_16 means it reads 16 bit number, later we convert to our desired range using line equation.

## Source Code
```python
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
```

## Observations
Potentiometer knob when rotated its resistance increase and decreases which evetually variates output current. We can say a potentiometer is simply a variable resistance.

## Concepts Learned
- Potentiometer can produce variable current, so it can be used to control speeds of motor or brightness of light using a knob.
- It provides output in 16 bit number, as we use read_u16 its range is then 256 to 65536
- Now that range is not useful to use we want range from 0 to 3.3
- So, using line equation we can get the voltage from 16 bit input number
```
Let y axis be voltage, x axis be 16 bit number
(y - y1) = m(x - x1)
As we have 4 points x = (0, 3.3) and y = (256, 65536) we can get slope m
m = y2 - y1 / x2 - x1

and the we can find y (our voltage) and x (input 16 bit number we getting)
```

