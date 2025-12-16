from Salad import Salad


class ZombieSalad(Salad):

    def grow(self) -> None:
        self.Weight -= 10
        print("Braaiiin")

    def __init__(self):
        super().__init__(" zombie")
