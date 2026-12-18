class Plant:
    def __init__(self, name: str, height: float, age: int) -> None:
        self.name = name
        self.height = height
        self.age = age

    def show(self) -> None:
        print(f"{self.name}: {self.height}cm, {self.age} days old")

    def grow(self, difference: int) -> None:
        self.height += difference
        self.height = round(self.height, 1)

    def aging(self, days: int) -> None:
        self.age += days

    def creation(self) -> None:
        print("Created: ", end="")


if __name__ == "__main__":
    plants = [
        Plant('Rose', 32, 30),
        Plant('Sunflower', 80, 45),
        Plant('Cactus', 15, 1322),
        Plant('Oak', 6, 33),
        Plant('Fern', 123, 65),
    ]

    print("=== Plant Factory Output ===")
    for plant in plants:
        plant.creation()
        plant.show()
