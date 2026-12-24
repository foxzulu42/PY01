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
                self._height = round((self._height + 0.8), 1)
                self.total_growth = round((self.total_growth + 0.8), 1)
            else:
                self._height = round((self._height + 0.2), 1)
                self.total_growth = round((self.total_growth + 0.2), 1)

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


if __name__ == "__main__":

    print("=== Plant Security System ===")
    rose = Plant('Rose', 15.0, 10)
    rose.creation()
    rose.show()
    print()
    rose.grow(25)
    rose.set_age(25)
    print()
    rose.set_height(-25)
    rose.set_age(-25)
    print()
    rose.current()
    rose.show()
