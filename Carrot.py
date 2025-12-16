from Vegetable import Vegetable


class Carrot(Vegetable):

    def grow(self) -> None:
        self.Weight += 1

    def __init__(self, name: str):
        super().__init__("carotte" + name, 100)
