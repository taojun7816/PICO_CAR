from machine import Pin, I2C
from pico_car import pico_car, ultrasonic, SSD1306_I2C

i2c = I2C()
oled = SSD1306_I2C()
