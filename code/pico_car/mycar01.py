from machine import Pin, I2C
from pico_car import SSD1306_I2C, pico_car
import time

car = pico_car()
def car_dance():
    car.Car_Run(100,100)
    time.sleep(1)

    car.Car_Back(100,100)
    time.sleep(1)

    car.Car_Left(0,100)
    time.sleep(1)

    car.Car_Right(100,0)
    time.sleep(1)

    car.Car_Stop()

i2c = I2C(1, scl=Pin(15), sda=Pin(14), freq=100000)
oled = SSD1306_I2C(128,32,i2c)
def display():
    oled.text('hello',0,0)
    oled.show()
    #oled.fill(0)
    oled.text('world',0,10)
    oled.show()

car_dance()
display()

