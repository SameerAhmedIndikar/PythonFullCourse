# 7_property_decorator.py
# Using @property, @setter, and @deleter decorators

class Celsius:
    def __init__(self, temperature=0):
        self._temperature = temperature

    @property
    def temperature(self):
        print("Getting temperature")
        return self._temperature

    @temperature.setter
    def temperature(self, value):
        if value < -273.15:
            raise ValueError("Temperature below -273.15 is not possible")
        print("Setting temperature")
        self._temperature = value

    @temperature.deleter
    def temperature(self):
        print("Deleting temperature")
        del self._temperature

if __name__ == "__main__":
    c = Celsius()
    c.temperature = 37
    print(c.temperature)
    del c.temperature
