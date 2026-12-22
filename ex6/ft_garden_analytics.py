class Plant:
    class Statistics:
        def __init__(self) -> None:
            self._grown = 0
            self._aged = 0
            self._shown = 0

        def show_stats(self) -> None:
            print(f"Stats: {self._grown} grow, ", end="")
            print(f"{self._aged} age, {self._shown} show")

        def count_grow(self) -> None:
            self._grown += 1

        def count_age(self) -> None:
            self._aged += 1

        def count_show(self) -> None:
            self._shown += 1

    def __init__(self, name: str, height: float, age: int) -> None:
        self.name = name
        self._height = height
        self._age = age
        self.stats = self.Statistics()

    def show(self) -> None:
        print(f"{self.name}: {self._height}cm, {self._age} days old")
        self.stats.count_show()

    def grow(self, difference: float) -> None:
        if (difference < 0):
            print("invalid input into grow")
            return
        self._height += difference
        self._height = round(self._height, 1)
        self.stats.count_grow()

    def aging(self, days: int) -> None:
        if (days < 0):
            print("invalid input into aging")
            return
        self._age += days
        self.stats.count_age()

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
    def agecheck(age: int) -> None:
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
        if bloom:
            self.seeds = 42

    def show(self) -> None:
        super().show()
        print(f"Seeds: {self.seeds}")


class Tree(Plant):
    class Statistics(Plant.Statistics):
        def __init__(self) -> None:
            super().__init__()
            self._shaded = 0

        def show_stats(self) -> None:
            super().show_stats()
            print(f"{self._shaded} shade")

        def count_shade(self) -> None:
            self._shaded += 1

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
            self.stats.count_shade()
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


def show_stats(plant: Plant) -> None:
    print(f"[statistics for {plant.name}]")
    plant.stats.show_stats()


def main() -> None:
    if __name__ == "__main__":
        flower = Flower('Rose', 15.0, 10, 'red', False)
        sunflower = Seed('Sunflower', 80.0, 45, 'yellow', False)
        tree = Tree('Oak', 200.0, 365, 5.0, False)

        print("=== Garden Statistics ===")

        print("=== Check year-old")
        Plant.agecheck(30)
        Plant.agecheck(367)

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
        tree.set_shade(True)
        show_stats(tree)

        print("\n=== Seed")
        sunflower.show()
        sunflower.set_blooming(False)
        print(f"[make {sunflower.name.lower()} grow, age and bloom]")
        sunflower.set_height(110)
        sunflower.set_age(65)
        sunflower.set_blooming(True)
        sunflower.show()
        show_stats(sunflower)

        print("\n=== Anonymous")
        tbd = Plant.tbd()
        tbd.show()
        show_stats(tbd)


main()
