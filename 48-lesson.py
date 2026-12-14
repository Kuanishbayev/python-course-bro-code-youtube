# Inheritance

class Animal:
    def __init__(self, name):
        self.name = name
        self.is_alive = True
    

    def eat(self):
        print(f"{self.name} is eating.")
    

    def sleep(self):
        print(f"{self.name} is asleep.")


class Dog(Animal):
    def speak(self):
        print("WOOF!")


class Cat(Animal):
    def speak(self):
        print("MEOW!")


class Mouse(Animal):
    def speak(self):
        print("SQUEEK!")

dog = Dog("Bobik")
cat = Cat("Tommy")
mouse = Mouse("Jerry")

# print(cat.name)
# print(mouse.is_alive)
# cat.eat()
# dog.sleep()

dog.speak()