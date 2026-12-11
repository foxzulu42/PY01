class Plant:
    def __init__(self, name: str, height: float, days: int) -> None:
        self.name = name
        self.height = height
        self.days = days

    def show(self) -> None:
        print(f"{self.name}: {self.height}cm, {self.days} days old")

    def grow(self) -> None:
        if self.name == "Rose":
            round(self.height + 0.8, 1)
        elif self.name == "Cactus":
            round(self.height + 0.2, 1)
        elif self.name == "Oak":
            round(self.height + 0.1, 1)
        elif self.name == "Fern":
            round(self.height + 2.1, 1)
        elif self.name == "Sunflower":
            round(self.height + 1.2, 1)
        else:
            raise ValueError(f"Unknown plant: {self.name}")

    def age(self) -> None:
        self.days += 1


def main() -> None:
    plants = [
        Plant('Rose', 32, 30),
        Plant('Sunflower', 80, 45),
        Plant('Cactus', 15, 1322),
        Plant('Oak', 6, 33),
        Plant('Fern', 123, 65),
    ]

    print("=== Plant Factory Output ===")
    for plant in plants:
        plant.show()


if __name__ == "__main__":
    main()
