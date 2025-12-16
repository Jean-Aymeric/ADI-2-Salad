from Vegetable import Vegetable


class Salad(Vegetable):

    def grow(self) -> None:
        self.Weight += 0.5

    def __init__(self, name: str):
        super().__init__("Salad" + name, 300)
