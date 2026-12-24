class Plant:
    def __init__(self, name: str, height: float, plant_age: int) -> None:
        self.name = name
        self._height = 0
        self.set_height(height)
        self._plant_age = 0
        self.set_age(plant_age)
        self.total_growth: float = 0
        self.stats = self.Statistics()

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

    def show(self) -> None:
        self.stats.count_show()
        print(f"{self.name}: {self._height}cm, {self._plant_age} days old")

    def grow(self, days: int) -> None:
        self.stats.count_grow()
        for _ in range (days):
            if self._plant_age < 20:
                self._height = round((self._height + 2.1), 1)
                self.total_growth = round((self.total_growth + 2.1), 1)
            else:
                self._height = round((self._height + 2.1), 1)
                self.total_growth = round((self.total_growth + 2.1), 1)

    def age(self, days: int) -> None:
        self.stats.count_age()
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

    @staticmethod
    def agecheck(plant_age):
        print(f"Is {plant_age} more than a year?", end="")
        if plant_age < 365:
            print("-> False")
        else:
            print("-> True")

    @classmethod
    def tbd(cls, name: str = "Unknown plant",
            height: float = 0.0, age: int = 0,
            ) -> "Plant":
        return cls(name, height, age)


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


class Seed(Flower):
    def __init__(self, name: str, height: float, plant_age: int,
                color: str, bloom: bool) -> None:
        super().__init__(name, height, plant_age, color, bloom)
        self.seeds = 0
        if self.blooming:
            self.seeds = 42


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
        flower.grow(23)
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
        sunflower.grow(110)
        sunflower.age(65)
        sunflower.set_blooming(True)
        sunflower.show()
        show_stats(sunflower)

        print("\n=== Anonymous")
        tbd = Plant.tbd()
        tbd.show()
        show_stats(tbd)


main()
