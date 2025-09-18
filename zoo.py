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
=======
    return "Meow!"
>>>>>>> branch-A
  
class Bird(Animal):
  def speak(self):
    return "Tweet!"
<<<<<<< HEAD
  
class Fish(Animal):
  def speak(self):
    return "Blub blub!"
  
=======

>>>>>>> branch-A
if __name__ == "__main__":
  animals = [Dog("Burek"), Cat("Mruczek"), Bird("Tweety"), Fish("Blub")]
  for a in animals:
    print(f"{a.name}: {a.speak()}")