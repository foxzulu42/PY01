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

    def creation(self) -> None:
        print("Created: ", end="")


if __name__ == "__main__":
    plants = [
        Plant('Rose', 25.0, 30),
        Plant('Oak', 200.0, 365),
        Plant('Cactus', 5.0, 90),
        Plant('Sunflower', 80.0, 45),
        Plant('Fern', 15.0, 120),
    ]

    print("=== Plant Factory Output ===")
    for plant in plants:
        plant.creation()
        plant.show()
