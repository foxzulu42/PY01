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
        print("Plant created: ", end="")

    def set_height(self, height: int) -> None:
        if height >= 0:
            self._height = height
            self.height += self._height
            print(f"Height updated: {self.height}cm")
        else:
            print(f"{self.name}: Error, height can't be nagative", end='\n')
            print("Height update rejected")

    def get_height(self) -> None:
        self._height

    def set_age(self, days: int) -> None:
        if days >= 0:
            self._days = days
            self.age += self._days
            print(f"Age updated: {self.age}cm")
        else:
            print(f"{self.name}: Error, age can't be nagative", end='\n')
            print("Height update rejected")

    def get_age(self) -> None:
        self._days

    def current(self) -> None:
        print("Current state: ", end="")


def main() -> None:
    # sunflower = Plant('Sunflower', 80, 45)
    # cactus = Plant('Cactus', 15, 1322)
    # oak = Plant('Oak', 6, 33)
    # fern = Plant('Fern', 123, 65)

    print("=== Plant Security System ===")
    rose = Plant('Rose', 30, 12)
    rose.creation()
    rose.show()
    print()
    rose.set_height(3)
    rose.set_age(13)
    print()
    rose.set_height(-3)
    rose.set_age(-8)
    print()
    rose.current()
    rose.show()



if __name__ == "__main__":
    main()
