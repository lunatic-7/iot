## Objective
- Simply create a blinking LED from LED pin

## Components Used
- Breadboard
- Rasberry Pi Pico
- 1 LED
- Jumper Wires
- 220 ohm Resistor

## Circuit
![Blinking LED](images/circuit.jpg)

1. Connect jumper wire one side to any GPIO, here GPIO15 and other side with LED long leg
2. Connect short leg of LED with resistior and resistor other end with GND

## Source Code

```python
from machine import Pin
from time import sleep

myLed = Pin(15, Pin.OUT)

while True:
    myLed.toggle()
    sleep(1)

```

## Observation
- LED was blinking fine

## Concepts Learned
- Always connect short end of LED with resistor and long end with input
- Resistor is impotant bc, without it LED will burn eg: 

```
(Without resistor)
I = V / R
I = 3.3 / 1 = 3.3A
Where LED can handle about 20mA
```

```
(With Resistor)
I = V / R
I = 3.3 / 220 = 0.015A = 15mA
It Works fine
```
