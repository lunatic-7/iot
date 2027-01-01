from machine import Pin, PWM, ADC
from time import sleep

out_pin = 16
adc_pin = 28

adc_out = ADC(adc_pin)

analog_out = PWM(Pin(out_pin))
analog_out.freq(1000)
analog_out.duty_u16(0)

# Voltages we can have
xmax = 65535
xmin = 256

# Calculated 16 bit max min value given by my potentiometer

ymax = 3.3
ymin = 0

# slope of y = mx
m = (ymax - ymin) / (xmax - xmin)

while True:
    pwm_val = adc_out.read_u16()
    
    # Coversion to volt just to visualize the volt (not necessary in this experiment)
    # (y - y1) = m (x - x1)  y1 = ymin = 0;  x1 = xmin = 256;  x1 = pot_val we getting, now we just need y which is val
    volt = m * (pwm_val - xmin)
    print(f"{pwm_val} P : {volt:.1f} V")
    
    analog_out.duty_u16(int(pwm_val))
    sleep(0.1)

