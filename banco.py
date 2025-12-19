
class Banco:
    moedas : int

    def __init__(self) -> None:
        self.moedas = 54

    def add_moedas(self, j : "Jogador", n_moedas : int) -> None:
        if j.moedas >= n_moedas:
            j.moedas -= n_moedas
            self.moedas += n_moedas
        else:
            print(f"{j.nome} não possui moedas suficientes para transferir {n_moedas}.")

    def remove(self, j : "Jogador", n_moedas : int) -> None:
        if self.moedas >= n_moedas:
            j.moedas += n_moedas
            self.moedas -= n_moedas
        else:
            retirado = self.moedas
            j.moedas += self.moedas
            self.moedas = 0
            print(f"Banco sem dinheiro suficiente. Valor solicitado: {n_moedas}, valor retirado: {retirado}")
        
    def __str__(self):
        txt = f"Saldo: {self.moedas}"
        return txt
        
