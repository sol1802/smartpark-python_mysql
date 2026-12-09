import mysql.connector

def conectar_banco(host,usuario,senha,porta,bancodedados):

    try:
        return mysql.connector.connect(
            host='localhost',
            user='root',
            password='admin',
            database='db_smartpark',
            port=3306,

        )
        print("Conexão efetuada com sucesso")
    except mysql.connector.Error as erro:
        print(erro)

conectar_banco("localhost","root","admin","3306","db_smartpark")