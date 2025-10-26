from machine import Pin, I2C
from pico_car import pico_car, ultrasonic, SSD1306_I2C

i2c = I2C(1, scl=Pin(15), sda=Pin(14), freq=400000)

car = pico_car()
ultrasonic = ultrasonic()
oled = SSD1306_I2C(128, 32, i2c)

while True:
    dist_acc = ultrasonic.Distance_accurate()
    print('dist acc %d' %dist_acc)
    oled.text('distance:', 0, 0)
    oled.text(str(dist_acc), 75, 0)
    
    oled.show()
    oled.fill(0)
    
