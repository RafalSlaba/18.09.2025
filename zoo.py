class Animal:
  def _init_(self, name):
    self.name = name

  def speak(self):
    return "Some sound"

class Dog(Animal):
  def speak(self):
    return "Woof!"

class Cat(Animal):
  def speak(self):
<<<<<<< HEAD

    return "Miau!"
  
class Bird(Animal):
  def speak(self):
    return "Tweet!"
  
class Fish(Animal):
  def speak(self):
    return "Blub blub!"

if __name__ == "__main__":
  animals = [Dog("Burek"), Cat("Mruczek"), Bird("Tweety"), Fish("Blub")]
  for a in animals:
    print(f"{a.name}: {a.speak()}")
=======
    return "Meow!"

if __name__ == "__main__":
  animals = [Dog("Burek"), Cat("Mruczek")]
  for a in animals:
    print(f"{a.name}: {a.speak()}")
>>>>>>> 13b3c909ea7df05b424ba7dd72e3a15d86a75fd9
