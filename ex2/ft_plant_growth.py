class Plant:
    def __init__(self, name: str, height: float, days: int) -> None:
        self.name = name
        self.height = height
        self.days = days

    def show(self) -> None:
        print(f"{self.name}: {self.height}cm, {self.days} days old")

    def grow(self) -> None:
        if self.name == "Rose":
            self.height = round(self.height + 0.8, 1)
        elif self.name == "Cactus":
            self.height = round(self.height + 0.2, 1)
        elif self.name == "Tree":
            self.height = round(self.height + 0.1, 1)
        else:
            raise ValueError(f"Unknown plant: {self.name}")

    def age(self) -> None:
        self.days += 1


def main() -> None:
    days = 10
    height = 30.0
    count = 7
    i = 1
    plant_1 = Plant('Tree', height, days)
    print("=== Garden Plant Growth ===")
    
    plant_1.show()
    for days in range(days, days + count):
        plant_1.grow()
        plant_1.age()
        print(f"=== Day {i} ===")
        plant_1.show()
        i += 1
    print("=== Growth this week: ===", round(plant_1.height - height, 1))


if __name__ == "__main__":
    main()
