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
