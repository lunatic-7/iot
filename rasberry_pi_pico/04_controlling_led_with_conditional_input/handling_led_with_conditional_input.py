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

