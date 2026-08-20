
class Memoria:

    def __init__(self, items:list = []):
        self._memoria = self.validar(items[:3])

    def validar(self, valor):
        memoria = []

        for i in valor:
            if not isinstance(i,str):
                raise AttributeError(f"KKK {i} não é uma str")

            if len(i) > 1:
                memoria.append(i[0])

            else:
                memoria.append(i)
        return memoria

    def colocar_caracter(self, letra:str):
            if len(self._memoria) > 3:
                self._memoria.pop(0)
                if len(letra) > 1:
                    self._memoria.append(letra[0].upper())
                    print(f"KKK A palavra {letra} foi reduzida !!")
                else:
                    self._memoria.append(letra.upper())
            else:
                self._memoria.append(letra[0].upper())
                if len(letra) > 1:
                    print(f"KKK A palavra {letra} foi reduzida !!")

    def acessar(self, letra:str):
        if not letra in self._memoria:
            raise ValueError(f"O {letra} não está na memoria !")

        self._memoria.remove(letra)
        self._memoria.append(letra)

    def __str__(self):
        return f"Memoria: {self._memoria}"
