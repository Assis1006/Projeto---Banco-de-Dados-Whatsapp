# Aplicação Python - WhatsApp

## Descrição

Esta aplicação foi desenvolvida em Python utilizando a biblioteca `psycopg2` para realizar operações CRUD sobre o banco de dados PostgreSQL criado para o projeto **Mistério SQL – O Vazamento da Patente Científica**.

O sistema simula funcionalidades básicas de um aplicativo de mensagens semelhante ao WhatsApp, permitindo o gerenciamento de usuários, grupos e mensagens armazenados no banco de dados.

A aplicação utiliza consultas SQL para interagir diretamente com o esquema `misterio_whatsapp`, criado durante a etapa de modelagem e implementação do banco de dados.

---

## Configuração da Conexão

A conexão com o banco é realizada através do comando:

```python
conn = psycopg2.connect(
    dbname="postgres",
    user="postgres",
    password="123456",
    host="localhost",
    port="5432"
)
```

Após a conexão, o sistema define o esquema utilizado:

```python
cursor.execute("SET search_path TO misterio_whatsapp")
```

---

## Funcionalidades Implementadas

### Gerenciamento de Usuários

* Criar usuário
* Listar usuários
* Atualizar usuário
* Remover usuário

### Gerenciamento de Grupos

* Criar grupo
* Listar grupos
* Atualizar grupo
* Remover grupo

### Gerenciamento de Mensagens

* Enviar mensagem
* Listar mensagens de um grupo
* Editar mensagem
* Apagar mensagem

### Gerenciamento de Participantes
* Adicionar usuário a um grupo
* Remover usuário de um grupo
* Listar participantes de um grupo

---

## Estrutura do Menu

```text
===== WHATSAPP =====
1  - Criar usuário
2  - Listar usuários
3  - Atualizar usuário
4  - Remover usuário

5  - Criar grupo
6  - Listar grupos
7  - Atualizar grupo
8  - Remover grupo

9  - Enviar mensagem para usuário
10 - Enviar mensagem para grupo
11 - Listar mensagens de usuário
12 - Listar mensagens de grupo

13 - Editar mensagem
14 - Apagar mensagem

15 - Adicionar usuário ao grupo
16 - Remover usuário do grupo
17 - Listar participantes de um grupo

0  - Sair
```

Cada opção executa uma função Python responsável por realizar consultas SQL no banco de dados.

---

# Exemplos de Utilização

## Exemplo 1 – Criando um novo usuário

Selecionando:

```text
1 - Criar usuário
```

Entrada:

```text
ID: 31
Telefone: +55 21 90000-0031
Nome: Carlos
```

Saída:

```text
Usuário criado.
```

---

## Exemplo 2 – Criando um grupo

Selecionando:

```text
5 - Criar grupo
```

Entrada:

```text
ID do grupo: 4
Nome do grupo: Equipe TCC
ID do criador: 31
```

Saída:

```text
Grupo criado.
```

O grupo passa a existir na tabela `grupos` e pode receber mensagens.

---

## Exemplo 3 – Enviando uma mensagem

Selecionando:

```text
10 - Enviar mensagem para grupo
```

Entrada:

```text
ID da mensagem: 100
ID remetente: 31
ID grupo: 4
Mensagem: Reunião amanhã às 14h.
```

Saída:

```text
Mensagem enviada.
```

A mensagem é armazenada na tabela `mensagens` juntamente com a data e horário atuais.

---

## Exemplo 4 – Consultando mensagens de um grupo

Selecionando:

```text
12 - Listar mensagens de grupo
```

Entrada:

```text
ID do grupo: 4
```

Saída:

```text
(100, 'Carlos', 'Reunião amanhã às 14h.', '2026-05-20 18:30:15')
```

O sistema realiza um `JOIN` entre as tabelas `mensagens` e `usuarios` para exibir o nome do remetente.

---

## Exemplo 5 – Removendo um usuário

Selecionando:

```text
4 - Remover usuário```

Entrada:

```text
ID do usuário: 31
```

Saída:

```text
Usuário removido.
```

Antes da remoção, o sistema exclui automaticamente as mensagens enviadas pelo usuário e seus registros de contato.

---

## Decisões de Implementação

### Remoção de Usuários

A tabela `mensagens` possui uma chave estrangeira que referencia a tabela `usuarios`.

Por esse motivo, não é possível remover diretamente um usuário que ainda possua mensagens cadastradas no sistema.

Para evitar erros de integridade referencial, a aplicação remove primeiro:

* mensagens enviadas pelo usuário;
* contatos associados ao usuário.

Somente após essas remoções o registro do usuário é excluído da tabela `usuarios`.

---

### Remoção de Grupos

A tabela `mensagens` também possui uma chave estrangeira que referencia a tabela `grupos`.

Assim, um grupo não pode ser removido enquanto existirem mensagens associadas a ele.

Por isso, a aplicação remove inicialmente todas as mensagens pertencentes ao grupo e somente depois remove o grupo.

Essa decisão garante que nenhuma referência inválida permaneça no banco de dados.

---

## Curiosidades Sobre o Projeto

### Integridade Referencial

O banco foi modelado utilizando chaves primárias e estrangeiras para garantir consistência entre os dados.

Isso significa que:

* uma mensagem sempre pertence a um usuário existente;
* um grupo sempre possui um criador válido;
* um contato sempre referencia usuários cadastrados;
* eventos administrativos só podem envolver usuários existentes.

---

### Semelhante a Aplicativos Reais

Apesar de ser um projeto acadêmico, o banco modela diversas funcionalidades encontradas em aplicativos de mensagens modernos:

* usuários;
* contatos;
* grupos;
* administradores;
* mensagens;
* histórico de participantes;
* visualizações;
* eventos administrativos.

Esses recursos tornam o projeto mais próximo de uma aplicação real.

---

## Execução

### 1. Criar o banco de dados

Abra o PostgreSQL (psql) no Windows:

```bash
psql -U postgres
```

Conectar no banco:

```bash
\c postgres
```

Criar tabelas:
```bash
\i criar_tabelas_whatsapp.sql
```

Inserir dados:
```bash
\i inserir_dados_whatsapp.sql
```

### 2. Instalar dependência

```bash
pip install psycopg2
```

### 3. Executar aplicação

```bash
python apply.py
```
---

## Objetivo Acadêmico

O projeto tem como objetivo demonstrar:

* modelagem relacional;
* uso de chaves primárias e estrangeiras;
* consultas SQL;
* integração entre Python e PostgreSQL;
* implementação de operações CRUD;
* manipulação de dados em bancos relacionais.

Além disso, o projeto mostra como consultas SQL podem ser utilizadas para investigar eventos, reconstruir atividades e descobrir informações ocultas através do relacionamento entre tabelas.
