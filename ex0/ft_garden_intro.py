def ft_garden_intro(name: str, height: float, age: int) -> None:

    print("=== Welcome to My Garden ===")
    print(f"Plant: {name}")
    print(f"Height: {height} cm")
    print(f"Age: {age} days")
    print("=== End of Program ===")


def main() -> None:
    name = 'Rose'
    height = 25
    age = 30
    ft_garden_intro(name, height, age)


if __name__ == "__main__":
    main()
