class Plant:
    def __init__(self, name: str, height: float, age: int) -> None:
        self.name = name
        self.height = height
        self.age = age


    def show(self) -> None:
        print(f"{self.name}: {self.height}cm, {self.age} days old")

    def grow(self, difference: int) -> None:
        self.height += difference
        self.height = round(self.height, 1)

    def aging(self, days: int) -> None:
        self.age += days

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
        print("just a test")

    @classmethod
    def tbd(cls, age: int) -> None:
        print(f"{cls.__name__}, age {age}")
    
class Flower(Plant):
    def __init__(self, name: str, height: float, age: int, color: str, bloom: bool) -> None:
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

    class Seed:
        def __init__(self, name: str, height: float, age: int, color: str, bloom: bool, seeds: int ) -> None:
            super().__init__(name, height, age, color, bloom) 

class Tree(Plant):
    def __init__(self, name: str, height: float, age: int, trunk_dia: int, shade: bool) -> None:
        super().__init__(name, height, age)
        self.trunk_dia = trunk_dia
        self.shade = shade

    def shading(self, shade: bool):
        if (shade == 0):
            print("tree does not produce shade")
        elif (shade == 1):
            print(f"Tree Oak now produces a shade of {self.height}cm long and {self.trunk_dia}cm wide.")

    def size(self, trink_dia: int):
        print(f"Trunk diameter: {self.trunk_dia}cm")

class Vegetable(Plant):
    def __init__(self, name: str, height: float, age: int, harvest_season: str, nutri: int) -> None:
        super().__init__(name, height, age)
        self.harvest_season = harvest_season
        self.nutri = nutri

    def harvest(self, harvest_season: str):
        print(f"Harvest season: {harvest_season}")

    def nutrition(self, nutri: int):
        print(f"Nutritional value: {nutri}")

if __name__ == "__main__":
   
    Vegetable.tbd(3)  # cls is Plant; age is 10