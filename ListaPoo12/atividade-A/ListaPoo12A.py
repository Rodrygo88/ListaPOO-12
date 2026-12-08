"""Exercícios de herança e polimorfismo da Lista POO 12A."""

from abc import ABC, abstractmethod
from math import pi, sqrt


class Retangulo:
    def __init__(self, b: float, h: float) -> None:
        self._b = float(b)
        self._h = float(h)

    def GetBase(self) -> float:
        return self._b

    def GetAltura(self) -> float:
        return self._h

    def CalcArea(self) -> float:
        return self._b * self._h

    def CalcDiagonal(self) -> float:
        return sqrt(self._b**2 + self._h**2)

    def ToString(self) -> str:
        return f"Retangulo(base={self._b:g}, altura={self._h:g})"

    def __str__(self) -> str:
        return self.ToString()


class Quadrado(Retangulo):
    def __init__(self, l: float) -> None:
        super().__init__(l, l)

    def ToString(self) -> str:
        return f"Quadrado(lado={self.GetBase():g})"


class Frete:
    def __init__(self, d: float, p: float) -> None:
        self._distancia = float(d)
        self._peso = float(p)

    def ValorFrete(self) -> float:
        return self._distancia * self._peso * 0.01

    def ToString(self) -> str:
        return f"Frete(distancia={self._distancia:g} km, peso={self._peso:g} kg)"

    def __str__(self) -> str:
        return self.ToString()


class FreteExpresso(Frete):
    def __init__(self, d: float, p: float, s: float) -> None:
        super().__init__(d, p)
        self._seguro = float(s)

    def ValorFrete(self) -> float:
        return 2 * super().ValorFrete() + 0.01 * self._seguro

    def ToString(self) -> str:
        return (
            f"FreteExpresso(distancia={self._distancia:g} km, "
            f"peso={self._peso:g} kg, seguro=R$ {self._seguro:.2f})"
        )


class Figura3D(ABC):
    @abstractmethod
    def GetVolume(self) -> float:
        """Retorna o volume da figura concreta."""
        raise NotImplementedError


class Esfera(Figura3D):
    def __init__(self, raio: float) -> None:
        self._raio = float(raio)

    def GetVolume(self) -> float:
        return (4 / 3) * pi * self._raio**3

    def ToString(self) -> str:
        return f"Esfera(raio={self._raio:g})"

    def __str__(self) -> str:
        return self.ToString()


class Cubo(Figura3D):
    def __init__(self, lado: float) -> None:
        self._lado = float(lado)

    def GetVolume(self) -> float:
        return self._lado**3

    def ToString(self) -> str:
        return f"Cubo(lado={self._lado:g})"

    def __str__(self) -> str:
        return self.ToString()


def main() -> None:
    print("1. Retângulos e quadrados")
    retangulo = Retangulo(5, 3)
    quadrado = Quadrado(4)
    for figura in (retangulo, quadrado):
        print(f"{figura} | área={figura.CalcArea():g} | diagonal={figura.CalcDiagonal():g}")

    print("\n2. Fretes")
    frete = Frete(100, 2)
    frete_expresso = FreteExpresso(100, 2, 500)
    for modalidade in (frete, frete_expresso):
        print(f"{modalidade} | valor=R$ {modalidade.ValorFrete():.2f}")

    print("\n3. Figuras 3D")
    figuras = (Esfera(3), Cubo(3))
    for figura in figuras:
        print(f"{figura} | volume={figura.GetVolume():.2f}")


if __name__ == "__main__":
    main()
