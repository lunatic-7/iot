## Objective
- To control LED's brightness using potentiometer input


## Components Used
- Rasberry Pi Pico
- Breadboard
- Jumper Wires
- 1 LED
- Potentiometer


## Circuit
![LED Brightness Control](images/circuit.jpeg)

- Do Potentiometer connections as we did in EXP-03 and EXP-05
- Connect LED's long leg with PWM (Pulse Width Modulation) pin and other with GND
- Here we have used GPIO16 for that, any GPIO with IC2 ca work as PWM
- We have set PWM's config like freq = 1000Hz means 1000 cycles per second
- And duty_u16 = 0 It means by default value of Voltage will be 0


## Source Code
```python
from machine import Pin, PWM, ADC
from time import sleep

out_pin = 16
adc_pin = 28

adc_out = ADC(adc_pin)

analog_out = PWM(Pin(out_pin))
analog_out.freq(1000)
analog_out.duty_u16(0)

xmax = 65535
xmin = 256

# 2^x these are x (exponent) values. We need to find this
ymax = 16
ymin = 0

# slope of y = mx
m = (ymax - ymin) / (xmax - xmin)

while True:
    pwm_val = adc_out.read_u16()

    expo_val = m * pwm_val
    # To make smoother transition and see LED changing brightness more easily from our eyes, we made the brighness lvl from 0 to 16
    # We have 2 is raised to the power here why! bc we know 2 ^ 16 will be our max ADC value which is 65536
    # If we wanted 0 to 50 brighness we needed to find with what power of 50 we can reach max 65536 for that we can do some math and find
    # 65536 = x^50, multiply both side with power of 1/50, it will be 65536^(1/50) = x so, x = 1.2483
    brightness = 2 ** expo_val
    print(f"{expo_val} exp : {pwm_val} P : {brightness} B")
    analog_out.duty_u16(int(brightness))

    sleep(0.1)

```


## Observations
- LED brigtness changes not smmothly perceivable with our eyes bc, we have a large range 0 to 65536 for brithness so we used range 0 to 16 using line equation and we know we can have 2^16 values so, to control brigness with more perceivable to eyes we have used 2^expo_val which we get and convert from potentiometer


## Concepts Leared
- PWM (Pulse Width Modulation) - Normally Pico can provide with 3.3 or 0 Volt not a continuous other volt like 1.5V 1V 2.2V, so to get these ranges as well we used PWM method from machine.
- Underneath it does what eg: we want 1.75V so it produces cycle of 3.3V and 0V for half half time of a cycle so quicly that it feels like 1.75, as avg of 3.3 + 0 / 2 = 1.75
- How we can increase value exponentially and brightness changes more perceivable
- If we wanted brightness lvl from 0 to 50. We will be setting range of 0 to 65526 with 0 to 50 using line equation, and further we can't do 2^50 at max value of potentiometer because 2^50 >>>> 65536 so, we change 2 with some value which fits for us within the range, we can get that using:
```
x^50 = = 65536
Divide both side with power of 1/50
x = (65536)^1/50
x will be around 1.2483
So, we can do 1.2483^expo

*Math is the Key to make most complex problems simpler*

- 
