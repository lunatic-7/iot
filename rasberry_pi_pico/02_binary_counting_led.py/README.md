## Objective
- To make LED blink in binary counts from 1 to 15 and repeat.


## Components Used
- Rasberry Pi Pico
- Breadboard
- Jumper Wires
- 4 LEDs
- 4 220 ohm resistors


## Circuit
- We have used GPIO5, GPIO4, GPIO3, GPIO2 for 4 LED outputs
- Pin.OUT means it will work as an output pin not input, it will give output to LED
- All LEDs are connected with thier resistors and resistors to ground.

## Source Code
```python
from machine import Pin
from time import sleep

led = [
    Pin(5, Pin.OUT),
    Pin(4, Pin.OUT),
    Pin(3, Pin.OUT),
    Pin(2, Pin.OUT),
]


while True:
    for number in range(16):
        for bit in range(4):
            led[bit].value((number >> bit) & 1)

        sleep(1)
```

## Observations
4 LEDs blinking in binary counting pattern


## Concepts Learned
- We were hardcoding each binary number code part from 1 to 15 but Getting each bit one by one using right shift >> like this (number >> bit) & 1 made our code very small.
- We can make one rail of ground on breadboard and can directly put other legs of resistors to that rail holes.
