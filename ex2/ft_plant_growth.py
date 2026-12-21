class Plant:
    def __init__(self, name: str, height: float, age: int) -> None:
        self.name = name
        self.height = height
        self.age = age

    def show(self) -> None:
        print(f"{self.name}: {self.height}cm, {self.age} days old")

    def grow(self, difference: float) -> None:
        self.height += difference
        self.height = round(self.height, 1)

    def aging(self, days: int) -> None:
        self.age += days


if __name__ == "__main__":
    days = 1
    duration = int(8)
    growing = float(0.8)

    plant_1 = Plant('Rose', 25.0, 30)
    plant_2 = Plant('Sunflower', 80.0, 45)
    plant_3 = Plant('Cactus', 15.0, 150)
    print("=== Garden Plant Growth ===")
    plant_1.show()
    for days in range(duration):
        if (days > 0):
            plant_1.grow(growing)
            plant_1.aging(1)
            print(f"=== Day {days} ===")
            plant_1.show()
    print(f"Growth this week: {round((duration - 1) * growing, 1)}cm")
