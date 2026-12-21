class Plant:
    class Statistics:
        def __init__(self) -> None:
            self.grown = 0
            self.aged = 0
            self.shown = 0
            self.shaded = 0

    def __init__(self, name: str, height: float,
                 age: int) -> None:
        self.name = name
        self._height = height
        self._age = age
        self.stats = self.Statistics()

    def show(self) -> None:
        print(f"{self.name}: {self._height}cm, {self._age} days old")
        self.stats.shown += 1

    def grow(self, difference: float) -> None:
        if (difference < 0):
            print("invalid input into grow")
            return
        self._height += difference
        self._height = round(self._height, 1)
        self.stats.grown += 1

    def aging(self, days: int) -> None:
        if (days < 0):
            print("invalid input into aging")
            return
        self._age += days
        self.stats.aged += 1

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
            print(f"Age updated: {self._age}cm")

    def get_age(self) -> int:
        return self._age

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
            ) -> "Plant":
        return cls(name, height, age)


class Flower(Plant):
    def __init__(self, name: str, height: float, age: int,
                 color: str, bloom: bool) -> None:
        super().__init__(name, height, age)
        self.color = color
        self.bloom = bloom

    def paint(self, color: str):
        print(f"Color: {color}")


class Seed(Flower):
    def __init__(self, name: str, height: float, age: int,
                 color: str, bloom: bool) -> None:
        super().__init__(name, height, age,
                         color, bloom)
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
                 trunk_dia: float, shade: bool, shaded: int) -> None:
        super().__init__(name, height, age)
        self.trunk_dia = trunk_dia
        self.shade = shade

    def shading(self, shade: bool):
        if (shade == 0):
            print("tree does not produce shade")
        elif (shade == 1):
            print("Tree Oak now produces a shade ", end="")
            print(f"of {self._height}cm, long and {self.trunk_dia}cm wide.")
            self.stats.shaded += 1

    def size(self, trunk_dia: float):
        self.trunk_dia = trunk_dia
        print(f"Trunk diameter: {self.trunk_dia}cm")


class Vegetable(Plant):
    def __init__(self, name: str, height: float, age: int,
                 harvest_season: str, nutri: int) -> None:
        super().__init__(name, height, age)
        self.harvest_season = harvest_season
        self.nutri = nutri

    def harvest(self, harvest_season: str):
        print(f"Harvest season: {harvest_season}")

    def nutrition(self, nutri: int):
        print(f"Nutritional value: {nutri}")


def show_stats(self, shaded=None) -> None:
    stats = self.stats
    print(f"[statistics for {self.name}]")
    print(f"Stats: {stats.grown} grow, ", end="")
    print(f"{stats.aged} age, {stats.shown} show")
    if (shaded is not None):
        print(f"{stats.shaded} shade")


def main() -> None:
    if __name__ == "__main__":
        flower = Seed('Rose', 15.0, 10, 'green', False)
        sunflower = Seed('Sunflower', 80.0, 45, 'green', False)
        tree = Tree('Oak', 200.0, 365, 5.0, False, 0)

        print("=== Garden Statistics ===")

        print("=== Check year-old")
        Plant.agecheck(Flower, 30)
        Plant.agecheck(Flower, 367)

        print("\n=== Flower")
        flower.show()
        flower.paint('red')
        flower.blooming(False)
        show_stats(flower)
        print(f"[asking the {flower.name} to grow and bloom]")
        flower.set_height(40)
        flower.set_height(0)
        flower.blooming(True)
        flower.show()
        flower.paint('red')
        show_stats(flower)

        print("\n=== Tree")
        tree.show()
        tree.size(10)
        show_stats(tree, False)
        print(f"[asking the {tree.name} to produce shade]")
        tree.shading(True)
        show_stats(tree, True)

        print("\n=== Seed")
        sunflower.show()
        sunflower.paint('yellow')
        sunflower.blooming(False)
        sunflower.seedout()
        print(f"[make {sunflower.name} grow, age and bloom]")
        sunflower.set_height(100)
        sunflower.set_age(20)
        sunflower.show()
        sunflower.paint('yellow')
        sunflower.blooming(True)
        sunflower.seedout()
        show_stats(sunflower)

        print("\n=== Anonymous")
        tbd = Plant.tbd()
        tbd.show()
        show_stats(tbd)


main()
