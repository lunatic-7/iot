## Objective
- Control an LED output with user conditional input


## Components Used
- Rasberry Pi Pico
- Breadboard
- Jumper Wires
- 1 LED
- 1 230 ohm resistor


## Circuit
- LED long leg connected with GPIO15 and short leg with resistor
- Using python's input() function to take user input and according to that we On Off the LED


## Source Code
```python
from machine import Pin

myLed = Pin(15, Pin.OUT)

while True:
    chk = input("Enter ON, OFF or TOGGLE to handle the LED conditionally: ")

    if chk == "ON":
        myLed.value(1)
    elif chk == "OFF":
        myLed.value(0)
    elif chk == "TOGGLE":
        myLed.toggle()
    else:
        print("Enter a valid input!!!")
```


## Observations
- LED getting controlled with user inputs


## Concepts Learned
- Conditional control with user input
