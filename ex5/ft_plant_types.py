class Plant:
    def __init__(self, name: str, height: float, plant_age: int) -> None:
        self.name = name
        self._height = 0
        self.set_height(height)
        self._plant_age = 0
        self.set_age(plant_age)
        self.total_growth: float = 0

    def show(self) -> None:
        print(f"{self.name}: {self._height}cm, {self._plant_age} days old")

    def grow(self, days: int) -> None:
        for _ in range (days):
            if self._plant_age < 20:
                self._height = round((self._height + 2.1), 1)
                self.total_growth = round((self.total_growth + 2), 1)
            else:
                self._height = round((self._height + 2.1), 1)
                self.total_growth = round((self.total_growth + 2), 1)

    def age(self, days: int) -> None:
        for _ in range (days):
            self._plant_age += 1

    def creation(self) -> None:
        print("Created: ", end="")

    def set_height(self, height: float) -> None:
        if height < 0:
            print(f"{self.name}: Error, height can't be nagative", end='\n')
            print("Height update rejected")
            return
        self._height = height
        print(f"Height updated: {self.get_height()}cm")

    def get_height(self) -> float:
        return self._height
    
    def set_age(self, plant_age: int) -> None:
        if plant_age < 0:
            print(f"{self.name}: Error, age can't be nagative", end='\n')
            print("Age update rejected")
            return
        self._plant_age = plant_age
        print(f"Age updated: {self.get_age()} days")

    def get_age(self) -> int:
        return self._plant_age

    def current(self) -> None:
        print("Current state: ", end="")


class Flower(Plant):
    def __init__(self, name: str, height: float, plant_age: int,
                 color: str, bloom: bool) -> None:
        super().__init__(name, height, plant_age)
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
    def __init__(self, name: str, _height: float, plant_age: int,
                 trunk_dia: float, shade: bool) -> None:
        super().__init__(name, _height, plant_age)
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
    def __init__(self, name: str, height: float, plant_age: int,
                 harvest_season: str) -> None:
        super().__init__(name, height, plant_age)
        self.harvest_season = harvest_season
        self.nv = 0

    def show(self) -> None:
        super().show()
        print(f"Harvest season: {self.harvest_season}")
        print(f"Nutritional value: {self.nv}")

    def grow(self, days: int) -> None:
        super().grow(days)
        if days > 0:
            self.nv += 10

    def age(self, days: int) -> None:
        super().age(days)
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
    veggie.age(20)
    veggie.grow(20)
    veggie.show()
