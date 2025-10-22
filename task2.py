class Appliance:
    def __init__(self, brand, model):
        self.brand = brand
        self.model = model

    def turn_on(self):
        print(f"{self.brand} {self.model} is now ON.")

    def turn_off(self):
        print(f"{self.brand} {self.model} is now OFF.")

class WashingMachine(Appliance):
    def __init__(self, brand, model, load_capacity):
        super().__init__(brand, model)
        self.load_capacity = load_capacity

    def start_wash_cycle(self):
        print(f"{self.brand} {self.model} with {self.load_capacity}kg capacity is starting the wash cycle.")

    def stop_wash_cycle(self):
        print(f"{self.brand} {self.model} has stopped the wash cycle.")

class Microwave(Appliance):
    def __init__(self, brand, model, power):
        super().__init__(brand, model)
        self.power = power

    def set_timer(self, minutes):
        print(f"{self.brand} {self.model} timer set for {minutes} minutes.")

    def start_cooking(self):
        print(f"{self.brand} {self.model} is cooking at {self.power}W power.")

class Refrigerator(Appliance):
    def __init__(self, brand, model, volume):
        super().__init__(brand, model)
        self.volume = volume

    def set_temperature(self, temperature):
        print(f"{self.brand} {self.model} temperature set to {temperature}°C.")

    def show_temperature(self):
        print(f"{self.brand} {self.model} current temperature is 4°C.")

wm = WashingMachine("LG", "Model 1", 7)
wm.turn_on()
wm.start_wash_cycle()
wm.stop_wash_cycle()
wm.turn_off()

mw = Microwave("Samsung", "Model 2", 800)
mw.turn_on()
mw.set_timer(5)
mw.start_cooking()
mw.turn_off()

fridge = Refrigerator("LG", "Model 3", 300)
fridge.turn_on()
fridge.set_temperature(4)
fridge.show_temperature()
fridge.turn_off()

