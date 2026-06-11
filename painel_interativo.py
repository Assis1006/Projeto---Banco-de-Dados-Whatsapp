import tkinter as tk
from tkinter import simpledialog, messagebox, scrolledtext, ttk
from datetime import datetime
from apply import conn, cursor

# =========================
# AUXILIARES DE INTERFACE
# =========================

def mostrar_resultado(titulo, colunas, linhas):
    janela = tk.Toplevel(root)
    janela.title(titulo)
    janela.geometry("600x400")
    janela.configure(bg="#075E54")

    texto = scrolledtext.ScrolledText(janela, width=70, height=20, font=("Consolas", 10))
    texto.pack(padx=10, pady=10, fill="both", expand=True)

    if colunas:
        texto.insert(tk.END, " | ".join(colunas) + "\n")
        texto.insert(tk.END, "-" * 60 + "\n")

    if linhas:
        for linha in linhas:
            texto.insert(tk.END, " | ".join(str(c) for c in linha) + "\n")
    else:
        texto.insert(tk.END, "Nenhum registro encontrado.\n")

    texto.configure(state="disabled")


def pedir_inteiro(titulo, mensagem):
    return simpledialog.askinteger(titulo, mensagem, parent=root)


def pedir_texto(titulo, mensagem):
    return simpledialog.askstring(titulo, mensagem, parent=root)


# =========================
# USUÁRIOS
# =========================

def gui_criar_usuario():
    id_usuario = pedir_inteiro("Criar Usuário", "ID:")
    if id_usuario is None:
        return

    telefone = pedir_texto("Criar Usuário", "Telefone:")
    if telefone is None:
        return

    nome = pedir_texto("Criar Usuário", "Nome:")
    if nome is None:
        return

    try:
        cursor.execute("""
            INSERT INTO usuarios (id_usuario, numero_telefone, nome_perfil)
            VALUES (%s, %s, %s)
        """, (id_usuario, telefone, nome))

        conn.commit()
        messagebox.showinfo("Sucesso", "Usuário criado.")

    except Exception as e:
        conn.rollback()
        messagebox.showerror("Erro", f"Erro ao criar usuário:\n{e}")


def gui_listar_usuarios():
    cursor.execute("""
        SELECT *
        FROM usuarios
        ORDER BY id_usuario
    """)

    colunas = [desc[0] for desc in cursor.description]
    mostrar_resultado("Usuários", colunas, cursor.fetchall())


def gui_atualizar_usuario():
    id_usuario = pedir_inteiro("Atualizar Usuário", "ID do usuário:")
    if id_usuario is None:
        return

    novo_nome = pedir_texto("Atualizar Usuário", "Novo nome:")
    if novo_nome is None:
        return

    try:
        cursor.execute("""
            UPDATE usuarios
            SET nome_perfil = %s
            WHERE id_usuario = %s
        """, (novo_nome, id_usuario))

        conn.commit()
        messagebox.showinfo("Sucesso", "Usuário atualizado.")

    except Exception as e:
        conn.rollback()
        messagebox.showerror("Erro", f"Erro ao atualizar usuário:\n{e}")


def gui_remover_usuario():
    id_usuario = pedir_inteiro("Remover Usuário", "ID do usuário:")
    if id_usuario is None:
        return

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
        messagebox.showinfo("Sucesso", "Usuário removido.")

    except Exception as e:
        conn.rollback()
        messagebox.showerror("Erro", f"Erro ao remover usuário:\n{e}")


# =========================
# GRUPOS
# =========================

def gui_criar_grupo():
    id_grupo = pedir_inteiro("Criar Grupo", "ID do grupo:")
    if id_grupo is None:
        return

    nome = pedir_texto("Criar Grupo", "Nome do grupo:")
    if nome is None:
        return

    criador = pedir_inteiro("Criar Grupo", "ID do criador:")
    if criador is None:
        return

    try:
        cursor.execute("""
            INSERT INTO grupos (id_grupo, nome_grupo, id_criador)
            VALUES (%s, %s, %s)
        """, (id_grupo, nome, criador))

        conn.commit()
        messagebox.showinfo("Sucesso", "Grupo criado.")

    except Exception as e:
        conn.rollback()
        messagebox.showerror("Erro", f"Erro ao criar grupo:\n{e}")


def gui_listar_grupos():
    cursor.execute("""
        SELECT *
        FROM grupos
        ORDER BY id_grupo
    """)

    colunas = [desc[0] for desc in cursor.description]
    mostrar_resultado("Grupos", colunas, cursor.fetchall())


def gui_atualizar_grupo():
    id_grupo = pedir_inteiro("Atualizar Grupo", "ID do grupo:")
    if id_grupo is None:
        return

    novo_nome = pedir_texto("Atualizar Grupo", "Novo nome:")
    if novo_nome is None:
        return

    try:
        cursor.execute("""
            UPDATE grupos
            SET nome_grupo = %s
            WHERE id_grupo = %s
        """, (novo_nome, id_grupo))

        conn.commit()
        messagebox.showinfo("Sucesso", "Grupo atualizado.")

    except Exception as e:
        conn.rollback()
        messagebox.showerror("Erro", f"Erro ao atualizar grupo:\n{e}")


def gui_remover_grupo():
    id_grupo = pedir_inteiro("Remover Grupo", "ID do grupo:")
    if id_grupo is None:
        return

    try:
        # 1. remover participantes do grupo (FK dependente)
        cursor.execute("""
            DELETE FROM participantes_grupo
            WHERE id_grupo = %s
        """, (id_grupo,))

        # 2. remover mensagens do grupo
        cursor.execute("""
            DELETE FROM mensagens
            WHERE id_grupo = %s
        """, (id_grupo,))

        # 3. remover o grupo
        cursor.execute("""
            DELETE FROM grupos
            WHERE id_grupo = %s
        """, (id_grupo,))

        conn.commit()
        messagebox.showinfo("Sucesso", "Grupo removido.")

    except Exception as e:
        conn.rollback()
        messagebox.showerror("Erro", f"Erro ao remover grupo:\n{e}")


# =========================
# MENSAGENS
# =========================

def gui_enviar_mensagem_usuario():
    id_msg = pedir_inteiro("Enviar Mensagem (Usuário)", "ID da mensagem:")
    if id_msg is None:
        return

    remetente = pedir_inteiro("Enviar Mensagem (Usuário)", "ID remetente:")
    if remetente is None:
        return

    destinatario = pedir_inteiro("Enviar Mensagem (Usuário)", "ID usuário destinatário:")
    if destinatario is None:
        return

    texto = pedir_texto("Enviar Mensagem (Usuário)", "Mensagem:")
    if texto is None:
        return

    try:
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
        messagebox.showinfo("Sucesso", "Mensagem privada enviada.")

    except Exception as e:
        conn.rollback()
        messagebox.showerror("Erro", f"Erro ao enviar mensagem:\n{e}")


def gui_enviar_mensagem_grupo():
    id_msg = pedir_inteiro("Enviar Mensagem (Grupo)", "ID da mensagem:")
    if id_msg is None:
        return

    remetente = pedir_inteiro("Enviar Mensagem (Grupo)", "ID remetente:")
    if remetente is None:
        return

    grupo = pedir_inteiro("Enviar Mensagem (Grupo)", "ID grupo:")
    if grupo is None:
        return

    texto = pedir_texto("Enviar Mensagem (Grupo)", "Mensagem:")
    if texto is None:
        return

    try:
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
        messagebox.showinfo("Sucesso", "Mensagem enviada ao grupo.")

    except Exception as e:
        conn.rollback()
        messagebox.showerror("Erro", f"Erro ao enviar mensagem:\n{e}")


def gui_listar_mensagens_usuario():
    usuario = pedir_inteiro("Listar Mensagens de Usuário", "ID usuário:")
    if usuario is None:
        return

    cursor.execute("""
        SELECT *
        FROM mensagens
        WHERE tipo_mensagem = 'PRIVADA'
        AND id_remetente = %s
        ORDER BY enviada_em
    """, (usuario,))

    colunas = [desc[0] for desc in cursor.description]
    mostrar_resultado(f"Mensagens Privadas do Usuário {usuario}", colunas, cursor.fetchall())


def gui_listar_mensagens_grupo():
    grupo = pedir_inteiro("Listar Mensagens", "ID do grupo:")
    if grupo is None:
        return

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

    colunas = ["id_mensagem", "remetente", "texto", "enviada_em"]
    mostrar_resultado(f"Mensagens do Grupo {grupo}", colunas, cursor.fetchall())


def gui_editar_mensagem():
    id_msg = pedir_inteiro("Editar Mensagem", "ID da mensagem:")
    if id_msg is None:
        return

    novo_texto = pedir_texto("Editar Mensagem", "Novo texto:")
    if novo_texto is None:
        return

    try:
        cursor.execute("""
            UPDATE mensagens
            SET texto_conteudo = %s
            WHERE id_mensagem = %s
        """, (novo_texto, id_msg))

        conn.commit()
        messagebox.showinfo("Sucesso", "Mensagem alterada.")

    except Exception as e:
        conn.rollback()
        messagebox.showerror("Erro", f"Erro ao editar mensagem:\n{e}")


def gui_apagar_mensagem():
    id_msg = pedir_inteiro("Apagar Mensagem", "ID da mensagem:")
    if id_msg is None:
        return

    try:
        cursor.execute("""
            DELETE FROM mensagens
            WHERE id_mensagem = %s
        """, (id_msg,))

        conn.commit()
        messagebox.showinfo("Sucesso", "Mensagem removida.")

    except Exception as e:
        conn.rollback()
        messagebox.showerror("Erro", f"Erro ao apagar mensagem:\n{e}")


# =========================
# PARTICIPANTES DO GRUPO
# =========================

def gui_adicionar_usuario_grupo():
    id_grupo = pedir_inteiro("Adicionar Usuário ao Grupo", "ID do grupo:")
    if id_grupo is None:
        return

    id_usuario = pedir_inteiro("Adicionar Usuário ao Grupo", "ID do usuário:")
    if id_usuario is None:
        return

    try:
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
        messagebox.showinfo("Sucesso", "Usuário adicionado ao grupo.")

    except Exception as e:
        conn.rollback()
        messagebox.showerror("Erro", f"Erro ao adicionar usuário ao grupo:\n{e}")


def gui_remover_usuario_grupo():
    id_grupo = pedir_inteiro("Remover Usuário do Grupo", "ID do grupo:")
    if id_grupo is None:
        return

    id_usuario = pedir_inteiro("Remover Usuário do Grupo", "ID do usuário:")
    if id_usuario is None:
        return

    try:
        cursor.execute("""
            DELETE FROM participantes_grupo
            WHERE id_grupo = %s
            AND id_usuario = %s
        """, (id_grupo, id_usuario))

        conn.commit()
        messagebox.showinfo("Sucesso", "Usuário removido do grupo.")

    except Exception as e:
        conn.rollback()
        messagebox.showerror("Erro", f"Erro ao remover usuário do grupo:\n{e}")


def gui_listar_participantes_grupo():
    id_grupo = pedir_inteiro("Listar Participantes", "ID do grupo:")
    if id_grupo is None:
        return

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

    colunas = ["id_usuario", "nome_perfil"]
    mostrar_resultado(f"Participantes do Grupo {id_grupo}", colunas, cursor.fetchall())


# =========================
# INTERFACE
# =========================

root = tk.Tk()

root.title("WhatsApp SQL")
root.geometry("500x600")
root.configure(bg="#075E54")


titulo = tk.Label(
    root,
    text="WhatsApp SQL",
    font=("Arial", 24, "bold"),
    bg="#075E54",
    fg="white"
)

titulo.pack(pady=20)


estilo = ttk.Style()
estilo.theme_use("default")
estilo.configure("TNotebook", background="#075E54", borderwidth=0)
estilo.configure(
    "TNotebook.Tab",
    background="#128C7E",
    foreground="white",
    font=("Arial", 10, "bold"),
    padding=(12, 6)
)
estilo.map("TNotebook.Tab", background=[("selected", "#25D366")])


abas = ttk.Notebook(root)
abas.pack(pady=10, padx=10, fill="both", expand=True)

aba_usuarios = tk.Frame(abas, bg="#075E54")
aba_grupos = tk.Frame(abas, bg="#075E54")
aba_mensagens = tk.Frame(abas, bg="#075E54")
aba_participantes = tk.Frame(abas, bg="#075E54")

abas.add(aba_usuarios, text="Usuários")
abas.add(aba_grupos, text="Grupos")
abas.add(aba_mensagens, text="Mensagens")
abas.add(aba_participantes, text="Participantes")


def criar_botao(frame_pai, texto, comando):

    botao = tk.Button(
        frame_pai,
        text=texto,
        command=comando,
        width=30,
        height=2,
        bg="#25D366",
        fg="white",
        font=("Arial", 11, "bold"),
        relief="flat",
        cursor="hand2"
    )

    botao.pack(pady=5)


criar_botao(aba_usuarios, "Criar Usuário", gui_criar_usuario)
criar_botao(aba_usuarios, "Listar Usuários", gui_listar_usuarios)
criar_botao(aba_usuarios, "Atualizar Usuário", gui_atualizar_usuario)
criar_botao(aba_usuarios, "Remover Usuário", gui_remover_usuario)

criar_botao(aba_grupos, "Criar Grupo", gui_criar_grupo)
criar_botao(aba_grupos, "Listar Grupos", gui_listar_grupos)
criar_botao(aba_grupos, "Atualizar Grupo", gui_atualizar_grupo)
criar_botao(aba_grupos, "Remover Grupo", gui_remover_grupo)

criar_botao(aba_mensagens, "Enviar Mensagem (Usuário)", gui_enviar_mensagem_usuario)
criar_botao(aba_mensagens, "Enviar Mensagem (Grupo)", gui_enviar_mensagem_grupo)
criar_botao(aba_mensagens, "Listar Mensagens de Usuário", gui_listar_mensagens_usuario)
criar_botao(aba_mensagens, "Listar Mensagens de um Grupo", gui_listar_mensagens_grupo)
criar_botao(aba_mensagens, "Editar Mensagem", gui_editar_mensagem)
criar_botao(aba_mensagens, "Apagar Mensagem", gui_apagar_mensagem)

criar_botao(aba_participantes, "Adicionar Usuário ao Grupo", gui_adicionar_usuario_grupo)
criar_botao(aba_participantes, "Remover Usuário do Grupo", gui_remover_usuario_grupo)
criar_botao(aba_participantes, "Listar Participantes de um Grupo", gui_listar_participantes_grupo)


root.mainloop()
conn.close()
