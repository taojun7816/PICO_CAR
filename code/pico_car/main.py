from machine import Pin, I2C
from pico_car import SSD1306_I2C, pico_car, ultrasonic, ir
import time

car = pico_car()
def car_dance(ir_str):
    
    if ir_str == 'forward':
        car.Car_Run(100,100)
        t_sleep=0.5
    elif ir_str == 'left':
        car.Car_Left(100,100)
        t_sleep=0.1
    elif ir_str == 'right':
        car.Car_Right(100,100)
        t_sleep=0.1
    elif ir_str == 'back':
        car.Car_Back(100,100)
        t_sleep=0.5
    else:
        car.Car_Stop()
        t_sleep=0.5
        
    time.sleep(t_sleep)


i2c = I2C(1, scl=Pin(15), sda=Pin(14), freq=100000)
oled = SSD1306_I2C(128,32,i2c)
def display():
    oled.text('hello',0,0)
    oled.show()
    #oled.fill(0)
    oled.text('world',0,10)
    oled.show()

ir = ir()
ir.Getir()

display()

ultrasonic = ultrasonic()

while True:
    dist = ultrasonic.Distance_accurate()
    ir_value = ir.Getir()
    if ir_value == 1:
        ir_str = 'forward'
    elif ir_value == 4:
        ir_str = 'left'
    elif ir_value == 6:
        ir_str = 'right'
    elif ir_value == 9:
        ir_str = 'back'
    else:
        ir_str ='None'
    
    oled.text('dist:',0,0)
    oled.text(str(dist), 50, 0)
    oled.text('ir:',0,10)
    oled.text(str(ir_value), 50, 10)
    oled.text('direc:',0,20)
    oled.text(ir_str, 50, 20)
    oled.show()
    oled.fill(0)
    
    car_dance(ir_str)
    
