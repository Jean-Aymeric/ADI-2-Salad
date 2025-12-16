from abc import ABC, abstractmethod


class Vegetable(ABC):
    __name: str
    __weight: float

    def __init__(self, name: str, weight: float):
        self.__name = name
        self.__weight = weight

    @property
    def Name(self) -> str:
        return self.__name

    @property
    def Weight(self) -> float:
        return self.__weight

    def __str__(self):
        return self.__name + "(" + str(self.__weight) + ")"

    @Weight.setter
    def Weight(self, weight: float) -> None:
        self.__weight = weight

    @abstractmethod
    def grow(self) -> None:
        pass
