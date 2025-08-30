class Band:
    def __init__(self, city: str, name_pet: str) -> None:
        self.city = city
        self.name_pet = name_pet

    def __str__(self) -> str:
        return f'{self.city}-{self.name_pet}'

if __name__ == "__main__":
    print("Welcome to the Band Name Generator!")
    city = input('Enter city: ')
    name = input('Enter name of your pet: ')
    band = Band(city, name)
    print(band)