class Veiculo:
    def __init__(self, placa, categoria, taxa_diaria, seguro):
        self.placa = placa
        self.categoria = categoria
        self.taxa_diaria = taxa_diaria
        self.seguro = seguro

class Carro(Veiculo):
    def __init__(self, placa, categoria, taxa_diaria, seguro):
        super().__init__(placa, categoria, taxa_diaria, seguro)

class Motorhome(Veiculo):
    def __init__(self, placa, categoria, taxa_diaria, seguro):
        super().__init__(placa, categoria, taxa_diaria, seguro)

class VeiculoFactory:
    @staticmethod
    def criar_veiculo(tipo, placa, categoria, taxa_diaria, seguro):
        tipo_lower = tipo.lower()
        if tipo_lower == "carro":
            return Carro(placa, categoria, taxa_diaria, seguro)
        elif tipo_lower == "motorhome":
            return Motorhome(placa, categoria, taxa_diaria, seguro)
        else:
            raise ValueError("Tipo de veículo inválido")