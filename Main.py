from Butternut import Butternut
from Carrot import Carrot
from CurlySalad import CurlySalad
from PinkCarrot import PinkCarrot
from SandCarrot import SandCarrot
from ZombieSalad import ZombieSalad

vegetableGarden = []
vegetableGarden.append(CurlySalad())
vegetableGarden.append(ZombieSalad())
vegetableGarden.append(SandCarrot())
vegetableGarden.append(PinkCarrot())
vegetableGarden.append(Butternut())
vegetableGarden.append(Carrot(" du medoc"))
for vegetable in vegetableGarden:
    print(vegetable)
    vegetable.grow()
    print(vegetable)
    print()
