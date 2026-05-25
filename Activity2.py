from abc import ABC, abstractmethod
class animal(ABC):
    def move(self):
        pass
class human(animal):
    def move(self):
        print("I can walk and run")
class tiger(animal):
    def move(self):
        print("I can walk and run and swim")
class snake(animal):
    def move(self):
        print("I can slither on the ground")
class bird(animal):
    def move(self):
        print("I can fly in the sky")
h = human()
h.move()
t = tiger()
t.move()
s = snake()
s.move()
b = bird()
b.move()