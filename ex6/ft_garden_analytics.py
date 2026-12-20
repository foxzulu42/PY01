class Plant:
    def __init__(self, name: str, height: float,
                 age: int, grown: int, aged: int,
                 shown: int) -> None:
        self.name = name
        self.height = height
        self.age = age
        self.aged = aged
        self.grown = grown
        self.shown = shown

    def show(self) -> None:
        print(f"{self.name}: {self.height}cm, {self.age} days old")
        self.shown += 1

    def grow(self, difference: int) -> None:
        self.height += difference
        self.height = round(self.height, 1)
        self.grown += 1

    def aging(self, days: int) -> None:
        self.age += days
        self.aged += 1

    def creation(self) -> None:
        print("Plant created: ", end="")

    def set_height(self, height: float) -> None:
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

    @staticmethod
    def agecheck(self, age: int) -> None:
        print(f"Is {age} days more than a year?", end="")
        if age < 365:
            print("-> False")
        if age >= 365:
            print("-> True")

    @classmethod
    def tbd(cls, age: int) -> None:
        print(f"{cls.__name__}, age {age}")


class Flower(Plant):
    def __init__(self, name: str, height: float, age: int,
                 grown: int, aged: int, shown: int,
                 color: str, bloom: bool) -> None:
        super().__init__(name, height, age, grown, aged, shown)
        self.color = color
        self.bloom = bloom

    def blooming(self, bloom):
        if (bloom == 1):
            print(f"{self.name} is blooming beautifully")
        elif (bloom == 0):
            print(f"{self.name} has not bloomed yet")

    def paint(self, color: str):
        print(f"Color: {color}")

    class Seed:
        def __init__(self, name: str, height: float, age: int,
                     grown: int, aged: int, shown: int,
                     color: str, bloom: bool, seeds: int) -> None:
            super().__init__(name, height, age,
                             grown, aged, shown, color, bloom)


class Tree(Plant):
    def __init__(self, name: str, height: float, age: int,
                 grown: int, aged: int, shown: int,
                 trunk_dia: int, shade: bool, shaded: int) -> None:
        super().__init__(name, height, age, grown, aged, shown)
        self.trunk_dia = trunk_dia
        self.shade = shade
        self.shaded = shaded

    def shading(self, shade: bool):
        if (shade == 0):
            print("tree does not produce shade")
        elif (shade == 1):
            print("Tree Oak now produces a shade", end="")
            print(f"of {self.height}cm, long and {self.trunk_dia}cm wide.")
            self.shaded += 1

    def size(self, trunk_dia: int):
        self.trunk_dia = trunk_dia
        print(f"Trunk diameter: {self.trunk_dia}cm")


class Vegetable(Plant):
    def __init__(self, name: str, height: float, age: int,
                 grown: int, aged: int, shown: int,
                 harvest_season: str, nutri: int) -> None:
        super().__init__(name, height, age, grown, aged, shown)
        self.harvest_season = harvest_season
        self.nutri = nutri

    def harvest(self, harvest_season: str):
        print(f"Harvest season: {harvest_season}")

    def nutrition(self, nutri: int):
        print(f"Nutritional value: {nutri}")


if __name__ == "__main__":
    flower = Flower('Rose', 15.0, 10, 0, 0, 0, 'green', False)
    sunflower = Flower('Sunflower', 80.0, 45, 0, 0, 0, 'green', False)
    tree = Tree('Oak', 200.0, 365, 0, 0, 0, 5.0, False, 0)
    veggie = Vegetable('Tomato', 5.0, 10, 0, 0, 0, 'spring', 0)

    print("=== Garden Statistics ===")

    print("=== Check year-old")
    Plant.agecheck(Flower, 30)
    Plant.agecheck(Flower, 367)

    print("\n=== Flower")
    flower.show()
    flower.paint('red')
    flower.blooming(False)
    print(f"[statistics for {flower.name}]")
    print(f"Stats: {flower.grown} grow,", end="")
    print(f"{flower.aged} age, {flower.shown} show")
    print(f"[asking the {flower.name} to grow and bloom]")
    flower.grow(10)
    flower.blooming(True)
    flower.show()
    flower.paint('red')
    print(f"[statistics for {flower.name}]")
    print(f"Stats: {flower.grown} grow,", end="")
    print(f"{flower.aged} age, {flower.shown} show")

    print("\n=== Tree")
    tree.show()
    tree.size(10)
    print(f"[statistics for {tree.name}]")
    print(f"Stats: {tree.grown} grow, {tree.aged} age,", end="")
    print(f"{tree.shown} show\n {tree.shaded} Shade")
    tree.shading(True)
    print(f"[statistics for {tree.name}]")
    print(f"Stats: {tree.grown} grow, {tree.aged} age,", end="")
    print(f"{tree.shown} show\n {tree.shaded} Shade")
    tree.shading(True)

    print("\n=== Seed")
    sunflower.show()
    sunflower.paint('yellow')
    sunflower.blooming(False)
    print(f"[make {sunflower.name} grow, age and bloom]")
    sunflower.grow(30)
    sunflower.aging(20)
    sunflower.show()
    sunflower.paint('yellow')
    sunflower.blooming(True)
    print(f"[statistics for {sunflower.name}]")
    print(f"Stats: {sunflower.grown} grow, {sunflower.aged} age, ", end="")
    print(f"{sunflower.shown} show")

    Vegetable.tbd(3)
