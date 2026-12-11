class Plant:
    def __init__(self, name: str, height: float, days: int) -> None:
        self.name = name
        self._height = height
        self._days = days

    def show(self) -> None:
        print(f"{self.name}: {self._height}cm, {self._days} days old")

    def grow(self) -> None:
        if self.name == "Rose":
            round(self._height + 0.8, 1)
        elif self.name == "Cactus":
            round(self._height + 0.2, 1)
        elif self.name == "Oak":
            round(self._height + 0.1, 1)
        elif self.name == "Fern":
            round(self._height + 2.1, 1)
        elif self.name == "Sunflower":
            round(self._height + 1.2, 1)
        else:
            raise ValueError(f"Unknown plant: {self.name}")

    def age(self) -> None:
        self._days += 1

    def set_height() -> None:
        self._height = 31

    def get_height() -> None:
        self._height

    def set_age() -> None:
        self._days = 31

    def get_age() -> None:
        self._days


def main() -> None:
    # plants = [
    #     Plant('Rose', 30, 30),
    #     Plant('Sunflower', 80, 45),
    #     Plant('Cactus', 15, 1322),
    #     Plant('Oak', 6, 33),
    #     Plant('Fern', 123, 65),
    # ]
    rose = Plant('Rose', 30, 12)
    rose.set_height(31)


    print("=== Plant Factory Output ===")
    for plant in plants:
        plant.show()


if __name__ == "__main__":
    main()
