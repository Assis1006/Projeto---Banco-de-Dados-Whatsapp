import psycopg2
from datetime import datetime

conn = psycopg2.connect(
    dbname="postgres",
    user="postgres",
    password="123456",
    host="localhost",
    port="5432"
)

cursor = conn.cursor()

cursor.execute("SET search_path TO misterio_whatsapp")


# =========================
# USUÁRIOS
# =========================

def criar_usuario():
    id_usuario = int(input("ID: "))
    telefone = input("Telefone: ")
    nome = input("Nome: ")

    cursor.execute("""
        INSERT INTO usuarios (id_usuario, numero_telefone, nome_perfil)
        VALUES (%s, %s, %s)
    """, (id_usuario, telefone, nome))

    conn.commit()
    print("Usuário criado.")


def listar_usuarios():
    cursor.execute("""
        SELECT *
        FROM usuarios
        ORDER BY id_usuario
    """)

    print("\nUSUÁRIOS")
    for usuario in cursor.fetchall():
        print(usuario)


def atualizar_usuario():
    id_usuario = int(input("ID do usuário: "))
    novo_nome = input("Novo nome: ")

    cursor.execute("""
        UPDATE usuarios
        SET nome_perfil = %s
        WHERE id_usuario = %s
    """, (novo_nome, id_usuario))

    conn.commit()
    print("Usuário atualizado.")


def remover_usuario():

    id_usuario = int(input("ID do usuário: "))

    try:
        cursor.execute("""
            DELETE FROM mensagens
            WHERE id_remetente = %s
        """, (id_usuario,))

        cursor.execute("""
            DELETE FROM contatos
            WHERE id_usuario = %s OR id_contato = %s
        """, (id_usuario, id_usuario))

        cursor.execute("""
            DELETE FROM usuarios
            WHERE id_usuario = %s
        """, (id_usuario,))

        conn.commit()
        print("Usuário removido.")

    except Exception as e:
        conn.rollback()
        print("Erro ao remover usuário:", e)


# =========================
# GRUPOS
# =========================

def criar_grupo():
    id_grupo = int(input("ID do grupo: "))
    nome = input("Nome do grupo: ")
    criador = int(input("ID do criador: "))

    cursor.execute("""
        INSERT INTO grupos (id_grupo, nome_grupo, id_criador)
        VALUES (%s, %s, %s)
    """, (id_grupo, nome, criador))

    conn.commit()
    print("Grupo criado.")


def atualizar_grupo():
    id_grupo = int(input("ID do grupo: "))
    novo_nome = input("Novo nome: ")

    cursor.execute("""
        UPDATE grupos
        SET nome_grupo = %s
        WHERE id_grupo = %s
    """, (novo_nome, id_grupo))

    conn.commit()
    print("Grupo atualizado.")


def remover_grupo():

    id_grupo = int(input("ID do grupo: "))

    cursor.execute("""
        DELETE FROM participantes_grupo
        WHERE id_grupo = %s
    """, (id_grupo,))

    cursor.execute("""
        DELETE FROM mensagens
        WHERE id_grupo = %s
    """, (id_grupo,))

    cursor.execute("""
        DELETE FROM grupos
        WHERE id_grupo = %s
    """, (id_grupo,))

    conn.commit()
    print("Grupo removido.")


def listar_grupos():
    cursor.execute("""
        SELECT *
        FROM grupos
        ORDER BY id_grupo
    """)

    for grupo in cursor.fetchall():
        print(grupo)


# =========================
# MENSAGENS
# =========================

def enviar_mensagem_usuario():
    id_msg = int(input("ID mensagem: "))
    remetente = int(input("ID remetente: "))
    destinatario = int(input("ID usuário destinatário: "))
    texto = input("Mensagem: ")

    cursor.execute("""
        INSERT INTO mensagens (
            id_mensagem,
            id_remetente,
            id_grupo,
            texto_conteudo,
            tipo_mensagem,
            enviada_em
        )
        VALUES (%s, %s, NULL, %s, 'PRIVADA', %s)
    """, (
        id_msg,
        remetente,
        texto,
        datetime.now()
    ))

    conn.commit()
    print("Mensagem privada enviada.")

def enviar_mensagem_grupo():
    id_msg = int(input("ID mensagem: "))
    remetente = int(input("ID remetente: "))
    grupo = int(input("ID grupo: "))
    texto = input("Mensagem: ")

    cursor.execute("""
        INSERT INTO mensagens (
            id_mensagem,
            id_remetente,
            id_grupo,
            texto_conteudo,
            tipo_mensagem,
            enviada_em
        )
        VALUES (%s, %s, %s, %s, 'GRUPO', %s)
    """, (
        id_msg,
        remetente,
        grupo,
        texto,
        datetime.now()
    ))

    conn.commit()
    print("Mensagem enviada ao grupo.")


def listar_mensagens_usuario():
    usuario = int(input("ID usuário: "))

    cursor.execute("""
        SELECT *
        FROM mensagens
        WHERE tipo_mensagem = 'PRIVADA'
        AND id_remetente = %s
        ORDER BY enviada_em
    """, (usuario,))

    for m in cursor.fetchall():
        print(m)

def listar_mensagens_grupo():

    grupo = int(input("ID do grupo: "))

    cursor.execute("""
        SELECT
            m.id_mensagem,
            u.nome_perfil,
            m.texto_conteudo,
            m.enviada_em
        FROM mensagens m
        JOIN usuarios u
            ON u.id_usuario = m.id_remetente
        WHERE m.id_grupo = %s
        AND m.tipo_mensagem = 'GRUPO'
        ORDER BY m.enviada_em
    """, (grupo,))

    mensagens = cursor.fetchall()

    if not mensagens:
        print("\nNenhuma mensagem encontrada nesse grupo.")
        return

    print("\n=== MENSAGENS DO GRUPO ===")
    for msg in mensagens:
        print(msg)

def editar_mensagem():

    id_msg = int(input("ID da mensagem: "))
    novo_texto = input("Novo texto: ")

    cursor.execute("""
        UPDATE mensagens
        SET texto_conteudo = %s
        WHERE id_mensagem = %s
    """, (novo_texto, id_msg))

    conn.commit()
    print("Mensagem alterada.")


def apagar_mensagem():

    id_msg = int(input("ID da mensagem: "))

    cursor.execute("""
        DELETE FROM mensagens
        WHERE id_mensagem = %s
    """, (id_msg,))

    conn.commit()
    print("Mensagem removida.")

# =========================
# PARTICIPANTES DO GRUPO
# =========================

def adicionar_usuario_grupo():

    id_grupo = int(input("ID do grupo: "))
    id_usuario = int(input("ID do usuário: "))

    cursor.execute("""
        INSERT INTO participantes_grupo (
            id_grupo,
            id_usuario,
            data_entrada
        )
        VALUES (%s, %s, %s)
    """, (
        id_grupo,
        id_usuario,
        datetime.now()
    ))

    conn.commit()
    print("Usuário adicionado ao grupo.")


def remover_usuario_grupo():

    id_grupo = int(input("ID do grupo: "))
    id_usuario = int(input("ID do usuário: "))

    cursor.execute("""
        DELETE FROM participantes_grupo
        WHERE id_grupo = %s
        AND id_usuario = %s
    """, (id_grupo, id_usuario))

    conn.commit()
    print("Usuário removido do grupo.")


def listar_participantes_grupo():

    id_grupo = int(input("ID do grupo: "))

    cursor.execute("""
        SELECT
            u.id_usuario,
            u.nome_perfil
        FROM participantes_grupo p
        JOIN usuarios u
            ON u.id_usuario = p.id_usuario
        WHERE p.id_grupo = %s
        ORDER BY u.nome_perfil
    """, (id_grupo,))

    participantes = cursor.fetchall()

    print("\nPARTICIPANTES DO GRUPO")

    for participante in participantes:
        print(participante)

# =========================
# MENU
# =========================

if __name__ == "__main__":

    while True:

        print("\n===== WHATSAPP =====")
        print("1  - Criar usuário")
        print("2  - Listar usuários")
        print("3  - Atualizar usuário")
        print("4  - Remover usuário")

        print("5  - Criar grupo")
        print("6  - Listar grupos")
        print("7  - Atualizar grupo")
        print("8  - Remover grupo")

        print("9  - Enviar mensagem para usuário")
        print("10 - Enviar mensagem para grupo")
        print("11 - Listar mensagens de usuário")
        print("12 - Listar mensagens de grupo")

        print("13 - Editar mensagem")
        print("14 - Apagar mensagem")

        print("15 - Adicionar usuário ao grupo")
        print("16 - Remover usuário do grupo")
        print("17 - Listar participantes de um grupo")

        print("0  - Sair")

        op = input("Escolha: ")

        if op == "1":
            criar_usuario()

        elif op == "2":
            listar_usuarios()

        elif op == "3":
            atualizar_usuario()

        elif op == "4":
            remover_usuario()

        elif op == "5":
            criar_grupo()

        elif op == "6":
            listar_grupos()

        elif op == "7":
            atualizar_grupo()

        elif op == "8":
            remover_grupo()

        elif op == "9":
            enviar_mensagem_usuario()

        elif op == "10":
            enviar_mensagem_grupo()

        elif op == "11":
            listar_mensagens_usuario()

        elif op == "12":
            listar_mensagens_grupo()

        elif op == "13":
            editar_mensagem()

        elif op == "14":
            apagar_mensagem()

        elif op == "15":
            adicionar_usuario_grupo()

        elif op == "16":
            remover_usuario_grupo()

        elif op == "17":
            listar_participantes_grupo()

        elif op == "0":
            print("Encerrando sistema...")
            break

        else:
            print("Opção inválida.")

    conn.close()