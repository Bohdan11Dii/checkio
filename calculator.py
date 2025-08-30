class Calculator:
    BILL = 150
    COUNT_PEOPLE = 5
    TIP = 12

    @classmethod
    def build(cls):
        result = (cls.BILL / cls.COUNT_PEOPLE) * ((cls.TIP / 100) + 1)
        return "{:.2f}".format(result)

if __name__ == '__main__':
    calculator = Calculator()
    print(calculator.build())