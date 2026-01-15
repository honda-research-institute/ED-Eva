class Calculator:
    def __init__(self, a, b):
        self.a = a
        self.b = b
        print("Calculator created with numbers {} and {}".format(self.a, self.b))

    def add_nums(self):
        return self.a + self.b

    def sub_nums(self):
        return self.a - self.b

    def mul_nums(self):
        return self.a * self.b

    def div_nums(self):
        return float(self.a) / float(self.b)
