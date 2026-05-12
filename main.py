import psycopg
import redis

#  Conexão com PostgreSQL
def conectar_postgres():
    try:
        conn = psycopg.connect(
            host="localhost",
            dbname="joao",
            user="postgres",
            password="1212",
            port=5432
        )
        print("Conectado ao PostgreSQL!")
        return conn
    except Exception as e:
        print("Erro ao conectar no PostgreSQL:", e)
        return None


#  Conexão com Redis
def conectar_redis():
    try:
        r = redis.Redis(
            host="localhost",
            port=6379,
            db=0,
            decode_responses=True  # retorna string ao invés de bytes
        )

        # Testa a conexão
        r.ping()

        print("Conectado ao Redis!")
        return r
    except Exception as e:
        print("Erro ao conectar no Redis:", e)
        return None


def consultar_tabela(opcao):
    conn = conectar_postgres()
    cur = conn.cursor()

    match opcao:
        case 1:
            cur.execute("SELECT * FROM aeronave;")
            if conn is None:
                print("Tabela: aeronave")
            else:
                print("Sem dados na tabela!")
        case 2:
            cur.execute("SELECT * FROM aeroporto;")
            print("Tabela: aeroporto")

        case 3:
            cur.execute("SELECT * FROM voo;")
            print("Tabela: voo")

        case 4:
            cur.execute("SELECT * FROM posicao_voo;")
            print("Tabela: posicao_voo")

        case _:
            print("Opção inválida!")
            cur.close()
            conn.close()
            return

    resultados = cur.fetchall()

    for linha in resultados:
        print(linha)

    cur.close()
    conn.close()


#  Menu simples
if __name__ == "__main__":
    print("1 - Aeronave")
    print("2 - Aeroporto")
    print("3 - Voo")
    print("4 - Posição do Voo")

    opcao = int(input("Escolha uma opção: "))
    consultar_tabela(opcao)
