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


if __name__ == "__main__":
    days = 1
    duration = int(8)
    growing = float(0.8)
    
    plant_1 = Plant('Rose', 25, 30)
    plant_2 = Plant('Sunflower', 80, 45)
    plant_3 = Plant('Cactus', 15, 150)
    print("=== Garden Plant Growth ===")

    for days in range(duration):
        plant_3.grow(growing)
        plant_3.aging(1)
        if (days > 0):
            print(f"=== Day {days} ===")
        plant_3.show()
    print("=== Growth this week: ===", round(duration * growing, 1))
