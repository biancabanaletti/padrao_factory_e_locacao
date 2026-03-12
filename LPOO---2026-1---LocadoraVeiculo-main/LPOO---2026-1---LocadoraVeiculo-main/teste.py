from model.locacao import *
from model.veiculo import *
from model.VeiculoFactory import VeiculoFactory

carro = Carro("ABC1D34", Categoria.ECONOMICO, 100, True)
locacao = Locacao(veiculo=carro, data_fim=None, data_inicio=None)

print("\n--- TESTANDO O PADRÃO STATE RESTRITIVO ---")

carro_estado = VeiculoFactory.criar_veiculo(
    "carro",
    "HJI3K45",
    Categoria.ECONOMICO,
    100.0,
    True
)

carro_estado.tentar_alugar()
carro_estado.tentar_alugar()
carro_estado.reter_na_frota_pra_conserto()
carro_estado.tentar_devolver()
carro_estado.reter_na_frota_pra_conserto()
carro_estado.tentar_alugar()