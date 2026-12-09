from config import TOTAL_VAGAS, TARIFA
from permanencias import registrar_entrada, atualizar_saida


def registrar_entradas(ocupadas, total_entradas):
    if ocupadas < TOTAL_VAGAS:
        ocupadas += 1
        total_entradas += 1

        modelo = input("Modelo do veículo: ")
        data = input("Data (AAAA-MM-DD): ")
        hora_entrada = input("Hora de entrada (HH:MM:SS): ")

        registrar_entrada(modelo, data, hora_entrada)

        print("=" * 40)
        print(f"|----** Entrada registrada com sucesso!! \n|----** Entradas: {total_entradas}")
        print("=" * 40)
        print(f"|----** Vagas ocupadas: {ocupadas}/{TOTAL_VAGAS}")
        print("=" * 40)
        print(f"|----** Vagas disponíveis: {TOTAL_VAGAS - ocupadas}")
        print("=" * 40)
    else:
        print("=" * 40)
        print("| ----** Entrada bloqueada: O estacionamento está lotado!! APERTE '3'Para consultar vagas")
        print("=" * 40)

    return ocupadas, total_entradas


def registrar_saidas(ocupadas, total_saidas, faturamento):
    if ocupadas > 0:
        ocupadas -= 1
        total_saidas += 1
        try:
            tempo = int(input("Tempo de permanência: "))
        except ValueError:
            print("Valor inválido!! Digite um número válido!!")
            ocupadas += 1
            total_saidas -= 1
            return ocupadas, total_saidas, faturamento

        if tempo < 1:
            print("Digite um número positivo!!")
            ocupadas += 1
            total_saidas -= 1
            return ocupadas, total_saidas, faturamento
        else:
            id_permanencia = int(input("ID da permanência: "))
            hora_saida = input("Hora de saída (HH:MM:SS): ")

            valor = tempo * TARIFA
            faturamento += valor

            atualizar_saida(id_permanencia, hora_saida, valor)

            print("=" * 30)
            print("===== COMPROVANTE DE SAÍDA =====")
            print(f"Tempo de permanência: {tempo} hora(s)")
            print(f"Valor cobrado por hora: R${TARIFA:.2f}")
            print(f"Total a pagar: R${valor:.2f}")
            print("Saída registrada com sucesso!!")
            print("=" * 30)
    else:
        print("=" * 40)
        print("|----** Operação recusada: Não há veículos estacionados!")
        print("=" * 40)

    return ocupadas, total_saidas, faturamento