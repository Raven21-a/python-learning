class Cat:
    def speak(self):
        print("Meow")


class Dog:
    def speak(self):
        print("Woof")


def make_sound(animal):
    animal.speak()


make_sound(Cat())
make_sound(Dog())