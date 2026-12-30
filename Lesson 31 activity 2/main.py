# Class animal

from abc import ABC, abstractmethod

class Animal(ABC):

    # Abstract method
    # Should be implemented by all sub-classes
    def move(self):
        pass

# Sub classes
class Human(Animal):

    def move(self):
        print("I can walk and run")

class Snake(Animal):

    def move(self):
        print("I can crawl")

class Dog(Animal):

    def move(self):
        print("I can bark")

class Lion(Animal):

    def move(self):
        print("I can bark")

# Driver code
R = Human()
R.move()

K = Snake()
K.move()

R = Dog()
R.move()

K = Lion()
K.move()
