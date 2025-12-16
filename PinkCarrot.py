from Carrot import Carrot


class PinkCarrot(Carrot):

    def grow(self) -> None:
        self.Weight += 1.5

    def __init__(self):
        super().__init__(" rose")
