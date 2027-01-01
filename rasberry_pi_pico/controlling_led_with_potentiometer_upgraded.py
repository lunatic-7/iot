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

