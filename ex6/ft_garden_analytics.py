class Plant:
    def __init__(self, name: str, height: float,
                 age: int, grown: float, aged: int,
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

    def grow(self, difference: float) -> None:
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

    def get_height(self) -> float:
        return self._height

    def set_age(self, days: int) -> None:
        if days >= 0:
            self._days = days
            self.age += self._days
            print(f"Age updated: {self.age}cm")
        else:
            print(f"{self.name}: Error, age can't be nagative", end='\n')
            print("Height update rejected")

    def get_age(self) -> int:
        return self._days

    def current(self) -> None:
        print("Current state: ", end="")

    @staticmethod
    def agecheck(self, age: int) -> None:
        print(f"Is {age} days more than a year?", end="")
        if age < 365:
            print("-> False")
        elif age >= 365:
            print("-> True")

    @classmethod
    def tbd(cls, name: str = "unknown plant",
            height: float = 0.0, age: int = 0,
            grown: float = 0, aged: int = 0, shown: int = 0) -> "Plant":
        return cls(name, height, age, grown, aged, shown)


class Flower(Plant):
    def __init__(self, name: str, height: float, age: int,
                 grown: float, aged: int, shown: int,
                 color: str, bloom: bool) -> None:
        super().__init__(name, height, age, grown, aged, shown)
        self.color = color
        self.bloom = bloom

    def paint(self, color: str):
        print(f"Color: {color}")


class Seed(Flower):
    def __init__(self, name: str, height: float, age: int,
                 grown: float, aged: int, shown: int,
                 color: str, bloom: bool) -> None:
        super().__init__(name, height, age,
                         grown, aged, shown, color, bloom)
        self.seeds: int = 0

    def blooming(self, bloom) -> None:  # moved from Flower-class
        if (bloom == 1):
            print(f"{self.name} is blooming beautifully")
            self.seeds += 50
        elif (bloom == 0):
            print(f"{self.name} has not bloomed yet")

    def seedout(self) -> None:
        print(f"Seeds:  {self.seeds}")


class Tree(Plant):
    def __init__(self, name: str, height: float, age: int,
                 grown: int, aged: int, shown: int,
                 trunk_dia: float, shade: bool, shaded: int) -> None:
        super().__init__(name, height, age, grown, aged, shown)
        self.trunk_dia = trunk_dia
        self.shade = shade
        self.shaded = shaded

    def shading(self, shade: bool):
        if (shade == 0):
            print("tree does not produce shade")
        elif (shade == 1):
            print("Tree Oak now produces a shade ", end="")
            print(f"of {self.height}cm, long and {self.trunk_dia}cm wide.")
            self.shaded += 1

    def size(self, trunk_dia: float):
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


def statistics(self, shaded=None) -> None:
    print(f"[statistics for {self.name}]")
    print(f"Stats: {self.grown} grow, ", end="")
    print(f"{self.aged} age, {self.shown} show")
    if (shaded is not None):
        print(f"{self.shaded} shade")


def main() -> None:
    if __name__ == "__main__":
        flower = Seed('Rose', 15.0, 10, 0, 0, 0, 'green', False)
        sunflower = Seed('Sunflower', 80.0, 45, 0, 0, 0, 'green', False)
        tree = Tree('Oak', 200.0, 365, 0, 0, 0, 5.0, False, 0)

        print("=== Garden Statistics ===")

        print("=== Check year-old")
        Plant.agecheck(Flower, 30)
        Plant.agecheck(Flower, 367)

        print("\n=== Flower")
        flower.show()
        flower.paint('red')
        flower.blooming(False)
        statistics(flower)
        print(f"[asking the {flower.name} to grow and bloom]")
        flower.grow(10)
        flower.blooming(True)
        flower.show()
        flower.paint('red')
        statistics(flower)

        print("\n=== Tree")
        tree.show()
        tree.size(10)
        statistics(tree, 0)
        print(f"[asking the {tree.name} to produce shade]")
        tree.shading(True)
        statistics(tree, 1)

        print("\n=== Seed")
        sunflower.show()
        sunflower.paint('yellow')
        sunflower.blooming(False)
        sunflower.seedout()
        print(f"[make {sunflower.name} grow, age and bloom]")
        sunflower.grow(30)
        sunflower.aging(20)
        sunflower.show()
        sunflower.paint('yellow')
        sunflower.blooming(True)
        sunflower.seedout()
        statistics(sunflower)

        print("\n=== Anonymous")
        tbd = Plant.tbd()
        tbd.show()
        statistics(tbd)


main()
