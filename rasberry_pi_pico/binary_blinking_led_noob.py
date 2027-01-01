from machine import Pin
from time import sleep

zeroth = Pin(2, Pin.OUT)
first = Pin(3, Pin.OUT)
second = Pin(4, Pin.OUT)
third = Pin(5, Pin.OUT)


while True:
    # 0   
    zeroth.value(0)
    first.value(0)
    second.value(0)
    third.value(0)
    sleep(1)
    
    # 1
    zeroth.value(0)
    first.value(0)
    second.value(0)
    third.value(1)
    sleep(1)
    
    # 2
    zeroth.value(0)
    first.value(0)
    second.value(1)
    third.value(0)
    sleep(1)
    
    # 3
    zeroth.value(0)
    first.value(0)
    second.value(1)
    third.value(1)
    sleep(1)
    
    # 4
    zeroth.value(0)
    first.value(1)
    second.value(0)
    third.value(0)
    sleep(1)
    
    # 5
    zeroth.value(0)
    first.value(1)
    second.value(0)
    third.value(1)
    sleep(1)
    
    # 6
    zeroth.value(0)
    first.value(1)
    second.value(1)
    third.value(0)
    sleep(1)
    
    # 7
    zeroth.value(0)
    first.value(1)
    second.value(1)
    third.value(1)
    sleep(1)
    
    # 8
    zeroth.value(1)
    first.value(0)
    second.value(0)
    third.value(0)
    sleep(1)
    
    # 9
    zeroth.value(1)
    first.value(0)
    second.value(0)
    third.value(1)
    sleep(1)
    
    # 10
    zeroth.value(1)
    first.value(0)
    second.value(1)
    third.value(0)
    sleep(1)
    
    # 11
    zeroth.value(1)
    first.value(0)
    second.value(1)
    third.value(1)
    sleep(1)
    
    # 12
    zeroth.value(1)
    first.value(1)
    second.value(0)
    third.value(0)
    sleep(1)
    
    # 13
    zeroth.value(1)
    first.value(1)
    second.value(0)
    third.value(1)
    sleep(1)
    
    # 14
    zeroth.value(1)
    first.value(1)
    second.value(1)
    third.value(0)
    sleep(1)
    
    # 15
    zeroth.value(1)
    first.value(1)
    second.value(1)
    third.value(1)
    sleep(1)
    

