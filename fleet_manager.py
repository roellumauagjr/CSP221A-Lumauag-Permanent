from abc import ABC, abstractmethod

class Robot(ABC):
    manufacturer = "CyberDyne Systems"
    population = 0

    def __init__(self, name, battery=100):
        self.name = name
        self.battery = battery
        Robot.population += 1

    @property
    def battery(self):
        return self._battery

    @battery.setter
    def battery(self, value):
        if value < 0:
            self._battery = 0
        elif value > 100:
            self._battery = 100
        else:
            self._battery = value

    def __str__(self):
        return f"{self.name} ({self.battery}% battery)"

    def __repr__(self):
        return f"{self.__class__.__name__}(name='{self.name}', battery={self.battery})"

    @abstractmethod
    def perform_task(self):
        pass

class CleaningRobot(Robot):
    def __init__(self, name, battery=100, dust_capacity=5):
        # Call the base class __init__ to handle name, battery clamping, and population
        super().__init__(name, battery)
        self.dust_capacity = dust_capacity
        
    def perform_task(self):
        cost = 15
        self.battery -= cost
        return f"{self.name} is sweeping the room. (-{cost}% battery)"

class DroneRobot(Robot):
    def __init__(self, name, battery=100, max_altitude=400):
        super().__init__(name, battery)
        self.max_altitude = max_altitude
        
    def perform_task(self):
        cost = 25
        self.battery -= cost
        return f"{self.name} is recording aerial footage at {self.max_altitude}ft. (-{cost}% battery)"