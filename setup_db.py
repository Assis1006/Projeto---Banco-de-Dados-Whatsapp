import psycopg2

conn = psycopg2.connect(
    dbname="postgres",
    user="postgres",
    password="123456",
    host="localhost",
    port="5432"
)
conn.autocommit = True

cursor = conn.cursor()

# Remove o schema antigo (se existir) para recomeçar do zero
cursor.execute("DROP SCHEMA IF EXISTS misterio_whatsapp CASCADE")

with open("criar_tabelas_whatsapp.sql", "r", encoding="utf-8") as f:
    cursor.execute(f.read())

with open("inserir_dados_whatsapp.sql", "r", encoding="utf-8") as f:
    cursor.execute(f.read())

print("Schema e dados criados com sucesso.")

cursor.close()
conn.close()
