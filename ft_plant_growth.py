class Plant:
    def __init__(self, name, height, age):
        self.name = name
        self.height = height
        self.age = age

    def show(self):
        print(f"{self.name}: {self.height}cm, {self.age} days old")

    def grow(self):
        if self.name == "Rose":
            return self.height + 0.8
        elif self.name == "Cactus":
            return self.height + 0.2
        elif self.name == "Tree":
            return self.height + 0.1

    def age(self):
        return self.age + 1


days = 10
height = 30.0
plant_1 = Plant('Rose', height, days)
plant_2 = Plant('Tree', height, days)
print("=== Garden Plant Growth ===")
plant_1.show()
round(plant_1.grow(), 1)
plant_1.show()
print("=== Growth this week: ===", round(plant_1.height - height, 1))
plant_2.show()
round(plant_2.grow(), 1)
plant_2.show()
print("=== Growth this week: ===", round(plant_2.height - height, 1))
