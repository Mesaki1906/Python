# Family Tree Trait

# 1. Create parent class with shared family traits
class FamilyMember:
    def __init__(self, eye_color, height_cm):
        self.eye_color = eye_color
        self.height_cm = height_cm

    def show_traits(self):
        print("Eye color: ", self.eye_color)
        print("Height (cm): ", self.height_cm)

# 2. Create the child class that inherits from FamilyMember
class Kid(FamilyMember):

    # 3. Give Kid its own details, plus the inherited traits
    def __init__(self, name, age, eye_color, height_cm):
        self.name = name
        self.age = age
        super().__init__(eye_color, height_cm)

    # 4. Override show_traits to add kids own details too
    def show_traits(self):
        print("Name: ", self.name)
        print("Age: ", self.age)
        super().show_traits()

    # 5. Add a brand jnew method only kid has
    def favorite_hobby(self, hobby):
        print(self.name, "loves", hobby)

# 6. Create kid object with real family trait values
child = Kid("maya", 10, "brown", 140)

# 7. Call the overridden method and the new method
child.show_traits()
child.favorite_hobby("painting")

# 8. Check weather Kid is really shubclass of Family member
print("Is kid a subclass of FamilyMember??? ", issubclass(Kid, FamilyMember))
