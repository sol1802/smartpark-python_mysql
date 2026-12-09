import mysql.connector
import conexao as c

cnn = c.conectar_banco('localhost', 'root', 'evelinda1401', 3306, 'db_smartpark')


def registrar_entrada(modelo, data, hora_entrada):
    try:
        cursor = cnn.cursor()
        sql = """INSERT INTO permanencias (modelo, data, hora_entrada) VALUES (%s, %s, %s)"""
        valores = (modelo, data, hora_entrada)
        cursor.execute(sql, valores)
        cnn.commit()
        print("ENTRADA REGISTRADA COM SUCESSO!")

    except mysql.connector.Error as err:
        print("ERRO:", err)

    finally:
        cursor.close()


def atualizar_saida(id, hora_saida, valor_pago):
    try:
        cursor = cnn.cursor()
        sql = """UPDATE permanencias SET hora_saida = %s, valor_pago = %s WHERE id = %s"""
        valores = (hora_saida, valor_pago, id)
        cursor.execute(sql, valores)
        cnn.commit()
        print("SAÍDA REGISTRADA COM SUCESSO!")

    except mysql.connector.Error as err:
        print("ERRO:", err)

    finally:
        cursor.close()