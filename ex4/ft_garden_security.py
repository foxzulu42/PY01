class Plant:
    def __init__(self, name: str, height: float, age: int) -> None:
        self.name = name
        self._height = height
        self._age = age

    def show(self) -> None:
        print(f"{self.name}: {self._height}cm, {self._age} days old")

    def grow(self, difference: float) -> None:
        if (difference < 0):
            print("invalid input into grow")
            return
        self._height += difference
        self._height = round(self._height, 1)

    def aging(self, days: int) -> None:
        if (days < 0):
            print("invalid input into aging")
            return
        self._age += days

    def creation(self) -> None:
        print("Plant created: ", end="")

    def set_height(self, height: float) -> None:
        if (height < 0):
            print(f"{self.name}: Error, height can't be nagative", end='\n')
            print("Height update rejected")
        elif height < self._height:
            print("Height cant decrease")
        else:
            self.grow(height - self._height)
            print(f"Height updated: {self._height}cm")

    def get_height(self) -> float:
        return self._height

    def set_age(self, days: int) -> None:
        if (days < 0):
            print(f"{self.name}: Error, age can't be nagative", end='\n')
            print("Age update rejected")
        elif (days < self._age):
            print("Age cant decrease")
        else:
            self.aging(days - self._age)
            print(f"Age updated: {self._age} days")

    def get_age(self) -> int:
        return self._age

    def current(self) -> None:
        print("Current state: ", end="")


if __name__ == "__main__":
    # sunflower = Plant('Sunflower', 80, 45)
    # cactus = Plant('Cactus', 15, 1322)
    # oak = Plant('Oak', 6, 33)
    # fern = Plant('Fern', 123, 65)

    print("=== Plant Security System ===")
    rose = Plant('Rose', 15.0, 10)
    rose.creation()
    rose.show()
    print()
    rose.set_height(25)
    rose.set_age(30)
    print()
    rose.set_height(-3)
    rose.set_age(-8)
    print()
    rose.current()
    rose.show()
