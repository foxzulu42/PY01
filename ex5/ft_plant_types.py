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
            print(f"Age updated: {self._age}cm")

    def get_age(self) -> int:
        return self._age

    def current(self) -> None:
        print("Current state: ", end="")


class Flower(Plant):
    def __init__(self, name: str, height: float, age: int,
                 color: str, bloom: bool) -> None:
        super().__init__(name, height, age)
        self.color = color
        self.bloom = bloom

    def blooming(self, bloom):
        if (bloom == 1):
            print("Rose is blooming beautifully")
        elif (bloom == 0):
            print("Rose has not bloomed yet")

    def paint(self, color: str):
        print(f"Color: {color}")


class Tree(Plant):
    def __init__(self, name: str, _height: float, age: int,
                 trunk_dia: float, shade: bool) -> None:
        super().__init__(name, _height, age)
        self.trunk_dia = trunk_dia
        self.shade = shade

    def shading(self, shade: bool):
        if (shade == 0):
            print("tree does not produce shade")
        elif (shade == 1):
            print("Tree Oak now produces a shade of ", end="")
            print(f"{self._height}cm long and {self.trunk_dia}cm wide.")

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


if __name__ == "__main__":
    flower = Flower('Rose', 15.0, 10, 'blue', False)
    tree = Tree('Oak', 200.0, 365, 5, False)
    veggie = Vegetable('Tomato', 5.0, 10, 'spring', 0)

    print("=== Garden Plant Types ===")
    print("===Flower")
    flower.show()
    flower.paint('red')
    flower.blooming(False)
    print(f"[asking the {flower.name} to bloom]")
    flower.show()
    flower.paint('red')
    flower.blooming(True)

    print("")
    print("===Tree")
    tree.show()
    tree.size(5.0)
    print(f"[asking the {tree.name} to produce shade]")
    tree.shading(True, )

    print("")
    print("===Vegetable")
    veggie.show()
    veggie.harvest('April')
    veggie.nutrition(0)
    tomatoage: int = 20
    print(f"[make {veggie.name} grow and age for {tomatoage} days]")
    veggie.set_height(42)
    veggie.set_age(tomatoage)
    veggie.show()
    veggie.harvest('April')
    veggie.nutrition(20)
