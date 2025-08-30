import string
import random

class GeneratePassword:
    def __init__(self, letter: int, symbol: int, number: int) -> None:
        self.letter = letter
        self.symbol = symbol
        self.number = number

    def generate_letters(self):
        letters = string.ascii_letters
        return "".join(random.choices(letters, k=self.letter))

    def generate_symbols(self):
        symbols = string.punctuation
        return "".join(random.choices(symbols, k=self.symbol))

    def generate_digits(self):
        digits = string.digits
        return "".join(random.choices(digits, k=self.number))

    def __str__(self):
        """Generate the password in sequence. Letters, symbols and numbers are randomly"""
        return f"{self.generate_letters()}{self.generate_symbols()}{self.generate_digits()}"

    def __repr__(self):
        """Advanced version of this password generator"""
        random_password = set(f"{self.generate_letters()}{self.generate_symbols()}{self.generate_digits()}")
        return "".join(random_password)


if "__main__" == __name__:
    letter_count = int(input("How many letters would you like in your password? "))
    symbol_count = int(input("How many symbols would you like? "))
    numbers = int(input("How many numbers would you like? "))

    password = GeneratePassword(letter_count, symbol_count, numbers)
    print(password)
    print(password.__repr__())