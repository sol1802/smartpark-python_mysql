from config import TOTAL_VAGAS, TARIFA
from financeiro import calcular_faturamento

def consultar_vagas(ocupadas):
    disponiveis = TOTAL_VAGAS - ocupadas
    taxa_ocupacao = (ocupadas/TOTAL_VAGAS) * 100
    print("="* 30)
    print("====== CONTROLE DE VAGAS ======")
    print(f"Capacidade total: {TOTAL_VAGAS}")
    print(f"Vagas ocupadas: {ocupadas}")
    print(f"Vagas disponíveis: {disponiveis}")
    print(f"Taxa de ocupação: {taxa_ocupacao:.0f}%")
    print("=" * 30)

def consultar_faturamento(faturamento, total_saidas):
    media = calcular_faturamento(faturamento,total_saidas)
    print ("=" * 30)
    print("====== CONSULTAR FATURAMENTO ======")
    print(f"Faturamento total: R$ {faturamento:.2f}")
    print(f"Saídas: {total_saidas}")
    print(f"Faturamento médio: R$ {media:.2f}")
    print("=" * 30)

def relatorio_movimentacao(total_entradas, total_saidas, ocupadas):
    disponiveis = TOTAL_VAGAS - ocupadas
    print("=" * 30)
    print(f"====== RELATÓRIO SAMARTPARK ======")
    print(f"Total de entradas: {total_entradas}")
    print(f"Total de saídas: {total_saidas}")
    print(f"Veículos estacionados: {ocupadas}")
    print(f"Vagas disponíveis: {disponiveis}")
    print("=" * 30)

def tabela_precos():
    print("=" * 30)
    print("====== TABELA DE PREÇOS (1 a 5h) ======")
    for hora in range(1,6):
     total = hora * TARIFA
    print(f"{hora} Hora(s): -> R$ {total:.2f} ")
    print("=" * 30)
