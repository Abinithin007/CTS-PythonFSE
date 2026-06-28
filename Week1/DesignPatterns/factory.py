class Dog:
    def speak(self):
        return "Dog says Woof!"


class Cat:
    def speak(self):
        return "Cat says Meow!"


class AnimalFactory:
    @staticmethod
    def create_animal(animal):
        if animal.lower() == "dog":
            return Dog()
        elif animal.lower() == "cat":
            return Cat()
        else:
            return None


choice = input("Enter animal (dog/cat): ")

animal = AnimalFactory.create_animal(choice)

if animal:
    print(animal.speak())
else:
    print("Invalid animal.")