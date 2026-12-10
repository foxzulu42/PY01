class Plant:
    def __init__(self, name, age, height):
        self.age = age
        self.height = height
        self.name = name

    def show(self):
            print(f"{self.name}: {self.height}cm, {self.age} days old")

    def grow(self):
        return 1

    def age(self):
        return

plant_1 = Plant('Rose', '25', '30')
print("=== Garden Plant Growth ===")
plant_1.show()
