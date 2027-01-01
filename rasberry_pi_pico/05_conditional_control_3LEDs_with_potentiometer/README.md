## Objective
- To conditionally control 3 LEDs according to the output value of Potentiometer


## Components Used
- Rasberry Pi Pico
- Breadboard
- Jumper Wires
- 3 x LEDs
- 3 x 220 ohm resistor
- Potentiometer


## Circuit
![3 LEDs Controlled with Potentiometer](images/circuit.jpeg)


- Okay Do Potentiometer connection with GPI28 as it supports ADC and other end will be connected to middle leg of potentiometer
- Other 2 legs of Potentiometer will be with 3.3V and GND how we did in Exp-03
- Now we have to make our LEDs connection with GPIOs here GPIO11, GPIO12, GPIO13
- These will be of different color LEDs each will light up at a range, we have set range of potentiometer map with 0 to 100 using line equation
- They will light up on range lvls eg: below 80 green, from 80 t0 93 blue, above 93 red


## Source Code
```python
from machine import ADC, Pin
from time import sleep

pot_pin = 28  # GPIO 28
my_pot = ADC(pot_pin)

# Calculated 16 bit max min value given by my potentiometer
xmax = 65535
xmin = 256

# Voltages we can have
ymax = 100
ymin = 0

# slope of y = mx
m = (ymax - ymin) / (xmax - xmin)

green = Pin(13, Pin.OUT)
blue = Pin(12, Pin.OUT)
red = Pin(11, Pin.OUT)

while True:
    pot_val = my_pot.read_u16() # u16 means we are reading a 16 bit number 2^16 = 65536
    # (y - y1) = m (x - x1)  y1 = ymin = 0;  x1 = xmin = 256;  x1 = pot_val we getting, now we just need y which is val
    val = m * (pot_val - xmin)
    print(f"{pot_val} P : {val:.1f} V")
    if val < 80:
        green.value(1)
        blue.value(0)
        red.value(0)
    elif val >= 80 and val < 94:
        green.value(0)
        blue.value(1)
        red.value(0)
    else:
        green.value(0)
        blue.value(0)
        red.value(1)

    sleep(1)

```

## Observations
How an input can be used for consitional ouput according to input values


## Concepts Learned,
How we can use line equation to fit the given range to any range
