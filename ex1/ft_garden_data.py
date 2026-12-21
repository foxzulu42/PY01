class Plant:
    def __init__(self, name: str, height: int, age: int) -> None:
        self.name = name
        self.height = height
        self.age = age

    def show(self) -> None:
        print(f"{self.name}: {self.height}cm, {self.age} days old")


if __name__ == "__main__":
    plant_1 = Plant('Rose', 25, 30)
    plant_2 = Plant('Sunflower', 80, 45)
    plant_3 = Plant('Cactus', 15, 120)

    plant_1.show()
    plant_2.show()
    plant_3.show()
