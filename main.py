class Rectangle:
    def __init__(self, width, height):
        self.width = width
        self.height = height

    def area(self):
        return self.width * self.height

class Square(Rectangle): # Square inherits from Rectangle
    def __init__(self, side_length):
        super().__init__(side_length, side_length) # Call parent's __init__



class Parent:
    def __init__(self, name, age):
        self.name = name
        self.age = age
        print(f"{self.name} is a Parent.")

    def introduce(self):
        return f"Hi, I'm {self.name} and I'm {self.age} years old."

class Child(Parent): # Child inherits from Parent
    def __init__(self, name, age, favorite_toy):
        super().__init__(name, age) # Call Parent's __init__
        self.favorite_toy = favorite_toy
        print(f"{self.name} is a Child.")

    def play(self):
        return f"{self.name} is playing with their {self.favorite_toy}."