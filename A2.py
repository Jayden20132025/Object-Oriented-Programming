# create class
class Vehicle:

    # create init method
    def __init__(self, max_speed, mileage):
    # bind the argument
        self.max_speed = max_speed
        self.mileage = mileage

# Object creation
modelX = Vehicle(240, 18)

# across the variables inside init method
print("Model Max speed", modelX.max_speed)
print("Model Mileage", modelX.mileage)
