from movimentacao import registrar_entradas, registrar_saidas
from relatorios import (
    consultar_faturamento,
    consultar_vagas,
    relatorio_movimentacao,
    tabela_precos,
)
import veiculos as v



def menu():
    ocupadas = 0
    total_entradas = 0
    total_saidas = 0
    faturamento = 0.0

    while True:
        print("=" * 32)
        print(" <-|::SMARTPARK SISTEMA::|-> ")
        print("=" * 32)
        print("1 - Registrar a entrada do veículo")
        print("2 - Registrar saída do veículo")
        print("3 - Consultar vagas disponíveis")
        print("4 - Consultar faturamento")
        print("5 - Relatório de movimentações")
        print("6 - Consultar tabela de preços")
        print("7 - Cadastrar veículo")
        print("8 - Atualizar veículo")
        print("9 - Deletar veículo")
        print("0 - Encerrar sistema")
        print("=" * 32)

        try:
            opcao = int(input("Escolha uma opção(0-9): "))

            if opcao == 1:
                ocupadas, total_entradas = registrar_entradas(ocupadas, total_entradas)
            elif opcao == 2:
                ocupadas, total_saidas, faturamento = registrar_saidas(
                    ocupadas, total_saidas, faturamento
                )
            elif opcao == 3:
                consultar_vagas(ocupadas)
            elif opcao == 4:
                consultar_faturamento(faturamento, total_saidas)
            elif opcao == 5:
                relatorio_movimentacao(total_entradas, total_saidas, ocupadas)
            elif opcao == 6:
                tabela_precos()
            elif opcao == 7:
                modelo = input("Insira o nome do modelo: ")
                placa = input("Insira a placa do veículo: ")
                v.inserir_veiculo(modelo, placa)
            elif opcao == 8:
                id = int(input("Insira o ID do veículo para atualizar: "))
                novo_modelo = input("Insira o novo modelo: ")
                nova_placa = input("Insira a nova placa: ")
                v.atualizar_veiculo(id, novo_modelo, nova_placa)
            elif opcao == 9:
                id_deletar = int(input("Insira o ID do veículo para deletar: "))
                v.deletar_veiculo([id_deletar])
            elif opcao == 0:
                if v.cnn and v.cnn.is_connected():
                    v.cnn.close()
                print("=" * 40)
                print("====== RESUMO FINAL ======")
                print(f"Total de veículos que entraram: {total_entradas}")
                print(f"Total de veículos que saíram: {total_saidas}")
                print(f"Faturamento Total: R$ {faturamento:.2f}")
                print("=" * 40)
                print("Encerrando o sistema SmartPark.... Até logo!\n")
                break
            else:
                print("Essa opção não existe! Por favor, digite um número de 0 a 9.")

        except ValueError:
            print("Valor inválido!! Digite um número válido!!")


if __name__ == "__main__":
    menu()