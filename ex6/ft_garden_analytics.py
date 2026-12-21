class Plant:
    class Statistics:
        def __init__(self) -> None:
            self.grown = 0
            self.aged = 0
            self.shown = 0

    def __init__(self, name: str, height: float, age: int) -> None:
        self.name = name
        self._height = height
        self._age = age
        self.stats = self.Statistics()

    def show(self) -> None:
        print(f"{self.name}: {self._height}cm, {self._age} days old")
        self.stats.shown += 1

    def grow(self, difference: float) -> None:
        self._height += difference
        self._height = round(self._height, 1)
        self.stats.grown += 1

    def aging(self, days: int) -> None:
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

    @staticmethod
    def agecheck(self, age: int) -> None:
        print(f"Is {age} days more than a year?", end="")
        if age < 365:
            print(" -> False")
        elif age >= 365:
            print(" -> True")

    @classmethod
    def tbd(cls, name: str = "Unknown plant",
            height: float = 0.0, age: int = 0,
            ) -> "Plant":
        return cls(name, height, age)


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


class Seed(Flower):
    def __init__(self, name: str, height: float, age: int,
                 color: str, bloom: bool) -> None:
        super().__init__(name, height, age,
                         color, bloom)
        self.seeds: int = 0

    def set_blooming(self, bloom: bool) -> None:
        super().set_blooming(bloom)
        if (bloom == 1):
            self.seeds += 42
        print(f"Seeds: {self.seeds}")


class Tree(Plant):
    class Statistics(Plant.Statistics):
        def __init__(self) -> None:
            super().__init__()
            self.shaded = 0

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

    def get_shade(self) -> bool:
        return self.shade

    def shading(self, shading: bool) -> None:
        self.set_shade(shading)

        if (shading == 1):
            self.stats.shaded += 1
            print(f"Tree {self.name} now produces a shade of ", end="")
            print(f"{self._height}cm long and {self.trunk_dia}cm wide.")


class Vegetable(Plant):
    def __init__(self, name: str, height: float, age: int,
                 harvest_season: str, nutri: int) -> None:
        super().__init__(name, height, age)
        self.harvest_season = harvest_season
        self.nutri = nutri

    def show(self) -> None:
        super().show()
        print(f"Harvest season: {self.harvest_season}")
        print(f"Nutritional value: {self.nutri}")

    def set_nutri(self, nutri: int) -> None:
        self.nutri = self.nutri + nutri


def show_stats(self) -> None:
    stats = self.stats
    print(f"[statistics for {self.name}]")
    print(f"Stats: {stats.grown} grow, ", end="")
    print(f"{stats.aged} age, {stats.shown} show")


def main() -> None:
    if __name__ == "__main__":
        flower = Seed('Rose', 15.0, 10, 'green', False)
        sunflower = Seed('Sunflower', 80.0, 45, 'green', False)
        tree = Tree('Oak', 200.0, 365, 5.0, False)

        print("=== Garden Statistics ===")

        print("=== Check year-old")
        Plant.agecheck(Flower, 30)
        Plant.agecheck(Flower, 367)

        print("\n=== Flower")
        flower.show()
        flower.set_blooming(False)
        show_stats(flower)
        print(f"[asking the {flower.name.lower()} to grow and bloom]")
        flower.set_height(23)
        flower.set_blooming(True)
        flower.show()
        show_stats(flower)

        print("\n=== Tree")
        tree.show()
        show_stats(tree)
        print(f"[asking the {tree.name.lower()} to produce shade]")
        tree.shading(True)
        show_stats(tree)

        print("\n=== Seed")
        sunflower.show()
        sunflower.set_blooming(False)
        print(f"[make {sunflower.name.lower()} grow, age and bloom]")
        sunflower.set_height(110)
        sunflower.set_age(65)
        sunflower.show()
        sunflower.set_blooming(True)
        show_stats(sunflower)

        print("\n=== Anonymous")
        tbd = Plant.tbd()
        tbd.show()
        show_stats(tbd)


main()
