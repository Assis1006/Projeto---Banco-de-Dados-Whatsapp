# Mistério SQL — O Vazamento da Patente Científica

## O Mistério

No dia **15/05/2026 às 08:00**, gráficos e códigos de uma patente científica sigilosa desenvolvida pelo laboratório de Bioinformática da universidade apareceram em um fórum concorrente.
O professor responsável afirma que os arquivos estavam disponíveis apenas dentro do grupo privado de WhatsApp do laboratório.
A investigação começa após a identificação de uma atividade suspeita durante a madrugada do vazamento.

Seu objetivo é utilizar consultas SQL para descobrir:

* quem permitiu o acesso ao invasor;
* quem conhecia o número suspeito;
* quem teve acesso aos arquivos;
* e quem foi o verdadeiro responsável intelectual pelo vazamento.


# Pista Inicial

Uma análise preliminar revelou que um participante desconhecido entrou no grupo do laboratório durante a madrugada do vazamento.

Investigue:

* quem entrou;
* quem adicionou esse participante;
* o que ele acessou;
* e quais usuários estavam envolvidos na ação.

Para isso, é disponibilizado as seguintes entidades:

* 1. Usuarios: armazena os usuários cadastrados na plataforma.
* 2. Contatos: representa a agenda pessoal de contatos de cada usuário.
* 3. Grupos: contém os grupos existentes na plataforma.No caso investigado, o principal grupo é: Laboratório Bioinfo.
* 4. Participantes_grupo: registra quem entrou e saiu dos grupos, incluindo horários de entrada e saída.
* 5. Eventos_grupo: armazena ações administrativas realizadas dentro dos grupos. Por exemplo,
adicionar participantes;
remover participantes;
promover administradores.
* 6. Mensagens: contém mensagens privadas e mensagens enviadas em grupos.
* 7. Visualizacoes: registra quais usuários visualizaram determinadas mensagens.

# Solução

## PASSO 1 — Identificar o invasor no grupo

```sql
SELECT u.nome_perfil, pg.data_entrada, pg.data_saida
FROM participantes_grupo pg
JOIN usuarios u ON u.id_usuario = pg.id_usuario
WHERE pg.id_grupo = 1
ORDER BY pg.data_entrada;
```

### Descoberta

Um usuário desconhecido (`id_usuario = 99`) entrou no grupo às `02:14` e saiu às `02:25`.


## PASSO 2 — Descobrir quem acessou primeiro os arquivos sigilosos

```sql
SELECT
    v.id_usuario,
    m.tipo_mensagem,
    v.visualizada_em
FROM visualizacoes v
JOIN mensagens m ON m.id_mensagem = v.id_mensagem
WHERE m.tipo_mensagem = 'IMAGEM'
ORDER BY v.visualizada_em;
```

### Descoberta

O usuário `99` visualizou imagens contendo os gráficos e códigos da patente poucos minutos após entrar no grupo.


## PASSO 3 — Descobrir quem adicionou o invasor

```sql
SELECT
    executor.nome_perfil AS quem_adicionou,
    alvo.id_usuario,
    eg.ocorrido_em
FROM eventos_grupo eg
JOIN usuarios executor ON executor.id_usuario = eg.id_usuario_executor
JOIN usuarios alvo ON alvo.id_usuario = eg.id_usuario_alvo
WHERE alvo.id_usuario = 99;
```

### Descoberta

O usuário responsável por adicionar o invasor ao grupo foi **Bruno**.


## PASSO 4 — Verificar ações realizadas por Bruno

```sql
SELECT
    eg.tipo_evento,
    eg.ocorrido_em,
    u.nome_perfil
FROM eventos_grupo eg
JOIN usuarios u ON u.id_usuario = eg.id_usuario_executor
WHERE eg.id_usuario_executor = 2
ORDER BY eg.ocorrido_em;
```

### Descoberta

Bruno realizou diversas ações administrativas no grupo, incluindo a entrada e remoção do invasor.


## PASSO 5 — Descobrir quem conhecia o número suspeito

```sql
SELECT
    u.nome_perfil,
    c.nome_salvo
FROM contatos c
JOIN usuarios u ON u.id_usuario = c.id_usuario
WHERE c.id_contato = 99;
```

### Descoberta

Apenas **Caio** possuía o número do invasor salvo em sua agenda.


## PASSO 6 — Investigar conversa entre Caio e Bruno

```sql
SELECT
    u.nome_perfil,
    m.texto_conteudo,
    m.enviada_em
FROM mensagens m
JOIN usuarios u ON u.id_usuario = m.id_remetente
WHERE m.id_conversa_privada = 500
ORDER BY m.enviada_em;
```

### Descoberta

As mensagens revelam que:

* Caio ordenou que Bruno adicionasse o invasor;
* Bruno demonstrou hesitação;
* Caio pressionou Bruno através de chantagem.


## PASSO 7 — Reconstruir a atividade da madrugada

```sql
SELECT
    u.nome_perfil,
    pg.data_entrada,
    pg.data_saida
FROM participantes_grupo pg
JOIN usuarios u ON u.id_usuario = pg.id_usuario
WHERE pg.data_entrada BETWEEN '2026-05-15 01:00:00' AND '2026-05-15 03:00:00'
ORDER BY pg.data_entrada;
```

### Descoberta

O invasor foi o único participante com atividade incomum naquele intervalo.


## PASSO FINAL — Linha do tempo do crime

```sql
SELECT
    v.visualizada_em AS momento,
    'Visualização da patente' AS evento
FROM visualizacoes v
WHERE v.id_usuario = 99

UNION

SELECT
    pg.data_entrada,
    'Entrada no grupo'
FROM participantes_grupo pg
WHERE pg.id_usuario = 99

UNION

SELECT
    pg.data_saida,
    'Saída do grupo'
FROM participantes_grupo pg
WHERE pg.id_usuario = 99

ORDER BY momento;
```

### Linha do tempo reconstruída

* 02:14 → invasor entra no grupo;
* 02:15 → imagens da patente são visualizadas;
* 02:25 → invasor é removido do grupo;
* 08:00 → patente aparece no fórum concorrente.


# Conclusão da Investigação

Após cruzar todas as evidências, conclui-se que:

* Bruno adicionou o invasor ao grupo;
* o invasor acessou os arquivos sigilosos;
* Caio era o único usuário que conhecia o número suspeito;
* Caio pressionou Bruno através de chantagem.

## Solução Final

* **Culpado intelectual:** Caio
* **Executor da ação:** Bruno
* **Invasor:** usuário 99
