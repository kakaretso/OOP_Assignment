# OOP_Assignment

# Object-Oriented Programming Activities 🏗️🎭

## 📌 Overview
This project demonstrates **Object-Oriented Programming (OOP)** principles in Python.  
It includes **Assignment 1: Designing Your Own Class** and **Activity 2: Polymorphism Challenge**.  
The examples cover **classes, inheritance, polymorphism, encapsulation, and method overriding**.

---

## 🖥️ Assignment 1: Design Your Own Class

### Classes Implemented
#### 1. `Device` (Parent Class)
- Attributes: `brand`, `model`
- Methods:
  - `device_info()`: Displays basic device information.

#### 2. `Smartphone` (Child Class of Device)
- Inherits from `Device`
- Additional Attributes: `storage`, `battery_life`, `is_on`
- Methods:
  - `power_on()`: Turns the smartphone on.
  - `power_off()`: Turns the smartphone off.
  - `install_app(app_name)`: Installs an app if the device is powered on.
  - **Polymorphism:** Overrides `device_info()` to display more details.

#### 3. `Tablet` (Child Class of Device)
- Inherits from `Device`
- Additional Attribute: `screen_size`
- Methods:
  - **Polymorphism:** Overrides `device_info()` to display tablet-specific info.

### Example Usage
```python
phone1 = Smartphone("Apple", "iPhone 14", 256, 20)
print(phone1.device_info())
print(phone1.power_on())
print(phone1.install_app("WhatsApp"))

tablet1 = Tablet("Lenovo", "Tab M10", 10.1)
print(tablet1.device_info())








🎭 Activity 2: Polymorphism Challenge
Classes Implemented
1. Vehicle (Parent Class)

Method: move()

2. Child Classes with Different move() Implementation

Car: "Driving 🚗"

Plane: "Flying ✈️"

Boat: "Sailing 🚤"

Bicycle: "Cycling 🚴"

Example Usage
vehicles = [Car(), Plane(), Boat(), Bicycle()]

for v in vehicles:
    print(v.move())

Output
Driving 🚗
Flying ✈️
Sailing 🚤
Cycling 🚴

✅ Key Concepts Demonstrated

Classes and Objects: Create real-world models like devices and vehicles.

Constructors (__init__) for initializing objects with unique values.

Inheritance: Child classes reuse and extend parent class functionality.

Polymorphism: Same method (device_info() or move()) behaves differently for each class.

Encapsulation: Attributes are accessed and modified through methods.

Code Reuse: Loops and method overriding make the code flexible and scalable.

📖 Conclusion

These exercises show how OOP principles make Python programs organized, reusable, and extendable.
You can easily add new devices, apps, or vehicles without rewriting existing code.