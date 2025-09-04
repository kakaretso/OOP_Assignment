# Parent class
class Device:
    def __init__(self, brand, model):
        self.brand = brand
        self.model = model
    
    def device_info(self):
        return f"Device: {self.brand} {self.model}"


# Child class (inherits from Device)
class Smartphone(Device):
    def __init__(self, brand, model, storage, battery_life):
        # Call parent constructor
        super().__init__(brand, model)
        self.storage = storage          # in GB
        self.battery_life = battery_life  # in hours
        self.is_on = False
    
    # Method to turn on the phone
    def power_on(self):
        self.is_on = True
        return f"{self.brand} {self.model} is now ON."
    
    # Method to turn off the phone
    def power_off(self):
        self.is_on = False
        return f"{self.brand} {self.model} is now OFF."
    
    # Method to install an app
    def install_app(self, app_name):
        if self.is_on:
            return f"Installing {app_name} on {self.brand} {self.model}..."
        else:
            return f"Cannot install {app_name}. Please power ON the device first."

    # Override parent method (Polymorphism)
    def device_info(self):
        return f"Smartphone: {self.brand} {self.model}, Storage: {self.storage}GB, Battery: {self.battery_life}hrs"


# Another Child class (Tablet) to show polymorphism
class Tablet(Device):
    def __init__(self, brand, model, screen_size):
        super().__init__(brand, model)
        self.screen_size = screen_size
    
    def device_info(self):
        return f"Tablet: {self.brand} {self.model}, Screen Size: {self.screen_size}\""


# Testing the classes
phone1 = Smartphone("Apple", "iPhone 14", 256, 20)
phone2 = Smartphone("Samsung", "Galaxy S23", 512, 25)

tablet1 = Tablet("Lenovo", "Tab M10", 10.1)

# Using methods
print(phone1.device_info())   # Polymorphic method
print(phone1.power_on())
print(phone1.install_app("WhatsApp"))

print(phone2.device_info())
print(phone2.power_off())
print(phone2.install_app("Instagram"))

print(tablet1.device_info())  # Polymorphism with different output
