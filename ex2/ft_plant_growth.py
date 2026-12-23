class Plant:
    def __init__(self, name: str, height: float, plant_age: int) -> None:
        self.name = name
        self.height = height
        self.plant_age = plant_age
        self.total_growth: float = 0

    def show(self) -> None:
        print(f"{self.name}: {self.height}cm, {self.plant_age} days old")

    def grow(self, days: int) -> None:
        for _ in range (days):
            if self.plant_age < 20:
                self.height = round((self.height + 0.8), 1)
                self.total_growth = round((self.total_growth + 0.8), 1)
            else:
                self.height = round((self.height + 0.2), 1)
                self.total_growth = round((self.total_growth + 0.2), 1)

    def age(self, days: int) -> None:
        for _ in range (days):
            self.plant_age += 1


if __name__ == "__main__":
    days = 1
    duration = int(8)

    plant_1 = Plant('Rose', 25.0, 30)
    plant_2 = Plant('Sunflower', 80.0, 45)
    plant_3 = Plant('Cactus', 15.0, 150)
    print("=== Garden Plant Growth ===")
    plant_1.show()
    for days in range(duration):
        if (days > 0):
            plant_1.grow(1)
            plant_1.age(3)
            print(f"=== Day {days} ===")
            plant_1.show()
    print(f"Growth this week: {round(plant_1.total_growth, 1)}cm")
