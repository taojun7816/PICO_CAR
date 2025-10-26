
car=pico_car()

for i in range(10):
    car.Car_Left(200,200)
    time.sleep(1)
    car.Car_Right(200,200)
    time.sleep(1)
    car.Car_Run(200,200)
    time.sleep(1)
    car.Car_Back(200,200)
    time.sleep(1)
    car.Car_Stop()
    time.sleep(1)
