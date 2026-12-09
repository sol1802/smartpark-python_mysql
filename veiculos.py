import mysql.connector

import conexao as c

cnn = c.conectar_banco('localhost', 'root', 'evelinda1401', 3306,'db_smartpark')

def inserir_veiculo(modelo, placa):
    try:
        cursor = cnn.cursor()
        sql = "INSERT INTO veiculos (modelo, placa) VALUES (%s, %s)"
        valores = (modelo, placa)
        cursor.execute(sql, valores)
        cnn.commit()
        print('Veículo inserido com sucesso!')

    except mysql.connector.Error as err:
        print("ERRO:", err)

    finally:
        cursor.close()

def atualizar_veiculo(id, modelo, placa):
    try:
        cursor = cnn.cursor()
        sql = "UPDATE veiculos SET modelo = %s, placa = %s WHERE id = %s"
        valores = (modelo, placa, id)
        cursor.execute(sql, valores)
        cnn.commit()
        print('Veículo atualizado com sucesso!')

    except mysql.connector.Error as err:
        print("ERRO:", err)

    finally:
        cursor.close()

def deletar_veiculo(ids):
    try:
        cursor = cnn.cursor()
        sql = "DELETE FROM veiculos WHERE id = %s"

        for id in ids:
            valores = (id,)
            cursor.execute(sql, valores)

        cnn.commit()
        print('Veículo(s) deletado(s) com sucesso!')

    except mysql.connector.Error as err:
        print("ERRO:", err)

    finally:
        cursor.close()

if __name__ == '__main__':
    modelo = input("Insira o nome do modelo: ")
    placa = input("Insira a placa do veículo: ")

    inserir_veiculo(modelo, placa)

    id_atualizar = int(input("Insira o ID do veículo para atualizar: "))
    novo_modelo = input("Insira o novo modelo: ")
    nova_placa = input("Insira a nova placa: ")
    atualizar_veiculo(id_atualizar, novo_modelo, nova_placa)

    id_deletar = int(input("Insira o ID do veículo para deletar: "))
    deletar_veiculo([id_deletar])