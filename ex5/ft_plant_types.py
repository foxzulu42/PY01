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

    def get_age(self) -> int:
        return self._age

    def current(self) -> None:
        print("Current state: ", end="")


class Flower(Plant):
    def __init__(self, name: str, height: float, age: int,
                 color: str, bloom: bool) -> None:
        super().__init__(name, height, age)
        self.color = color
        self.blooming = bloom

    def show(self) -> None:
        super().show()
        print(f"Color: {self.color}")
        if (self.blooming is True):
            print(f"{self.name} is blooming beautifully!")
        elif (self.blooming is False):
            print(f"{self.name} has not bloomed yet")

    def set_blooming(self, bloom: bool) -> None:
        self.blooming = bloom


class Tree(Plant):
    def __init__(self, name: str, _height: float, age: int,
                 trunk_dia: float, shade: bool) -> None:
        super().__init__(name, _height, age)
        self.trunk_dia = trunk_dia
        self.set_shade(shade)

    def show(self) -> None:
        super().show()
        print(f"Trunk diameter: {self.trunk_dia}cm")

    def set_shade(self, shade: bool) -> None:
        self.shade = shade
        if shade:
            print(f"Tree {self.name} now produces a shade of ", end="")
            print(f"{self._height}cm long and {self.trunk_dia}cm wide.")

    def get_shade(self) -> bool:
        return self.shade


class Vegetable(Plant):
    def __init__(self, name: str, height: float, age: int,
                 harvest_season: str) -> None:
        super().__init__(name, height, age)
        self.harvest_season = harvest_season
        self.nv = 0

    def show(self) -> None:
        super().show()
        print(f"Harvest season: {self.harvest_season}")
        print(f"Nutritional value: {self.nv}")

    def grow(self, difference: float) -> None:
        super().grow(difference)
        if difference > 0:
            self.nv += 10

    def aging(self, days: int) -> None:
        super().aging(days)
        if days > 0:
            self.nv += 10


if __name__ == "__main__":
    flower = Flower('Rose', 15.0, 10, 'red', False)
    tree = Tree('Oak', 200.0, 365, 5.0, False)
    veggie = Vegetable('Tomato', 5.0, 10, 'April')

    print("=== Garden Plant Types ===")
    print("=== Flower")
    flower.show()
    print(f"[asking the {flower.name} to bloom]")
    flower.set_blooming(True)
    flower.show()

    print("\n=== Tree")
    tree.show()
    print(f"[asking the {tree.name.lower()} to produce shade]")
    tree.set_shade(True)

    print("\n=== Vegetable")
    veggie.show()
    tomatoage: int = 30
    print(f"[make {veggie.name.lower()} grow and age for "
          f"{tomatoage - veggie.get_age()} days]")
    veggie.set_height(47)
    veggie.set_age(tomatoage)
    veggie.show()
