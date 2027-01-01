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
    

