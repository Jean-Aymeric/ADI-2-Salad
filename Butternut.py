from Vegetable import Vegetable


class Butternut(Vegetable):

    def grow(self) -> None:
        self.Weight += 10

    def __init__(self):
        super().__init__("Butternut", 1000)
