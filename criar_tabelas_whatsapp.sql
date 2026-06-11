CREATE SCHEMA misterio_whatsapp;

SET search_path TO misterio_whatsapp;

---------------------------------------------------
-- USUÁRIOS
---------------------------------------------------

CREATE TABLE usuarios (
    id_usuario INT PRIMARY KEY,
    numero_telefone VARCHAR(20) NOT NULL UNIQUE,
    nome_perfil VARCHAR(100) NOT NULL
);

---------------------------------------------------
-- CONTATOS
---------------------------------------------------

CREATE TABLE contatos (
    id_usuario INT,
    id_contato INT,
    nome_salvo VARCHAR(100) NOT NULL,

    PRIMARY KEY (id_usuario, id_contato),

    FOREIGN KEY (id_usuario)
        REFERENCES usuarios(id_usuario),

    FOREIGN KEY (id_contato)
        REFERENCES usuarios(id_usuario)
);

---------------------------------------------------
-- GRUPOS
---------------------------------------------------

CREATE TABLE grupos (
    id_grupo INT PRIMARY KEY,
    nome_grupo VARCHAR(100) NOT NULL,

    id_criador INT,

    FOREIGN KEY (id_criador)
        REFERENCES usuarios(id_usuario)
);

---------------------------------------------------
-- PARTICIPANTES DO GRUPO
---------------------------------------------------

CREATE TABLE participantes_grupo (
    id_grupo INT,
    id_usuario INT,

    cargo VARCHAR(20) DEFAULT 'MEMBRO',

    data_entrada TIMESTAMP NOT NULL,

    data_saida TIMESTAMP NULL,

    PRIMARY KEY (
        id_grupo,
        id_usuario,
        data_entrada
    ),

    FOREIGN KEY (id_grupo)
        REFERENCES grupos(id_grupo),

    FOREIGN KEY (id_usuario)
        REFERENCES usuarios(id_usuario)
);

---------------------------------------------------
-- EVENTOS DO GRUPO
---------------------------------------------------

CREATE TABLE eventos_grupo (
    id_evento INT PRIMARY KEY,

    id_grupo INT NOT NULL,

    id_usuario_alvo INT NOT NULL,

    id_usuario_executor INT NOT NULL,

    tipo_evento VARCHAR(30) NOT NULL,

    ocorrido_em TIMESTAMP NOT NULL,

    FOREIGN KEY (id_grupo)
        REFERENCES grupos(id_grupo),

    FOREIGN KEY (id_usuario_alvo)
        REFERENCES usuarios(id_usuario),

    FOREIGN KEY (id_usuario_executor)
        REFERENCES usuarios(id_usuario)
);

---------------------------------------------------
-- MENSAGENS
---------------------------------------------------

CREATE TABLE mensagens (
    id_mensagem INT PRIMARY KEY,

    id_remetente INT NOT NULL,

    id_grupo INT NULL,

    id_conversa_privada INT NULL,

    texto_conteudo TEXT,

    tipo_mensagem VARCHAR(20) NOT NULL,

    enviada_em TIMESTAMP NOT NULL,

    FOREIGN KEY (id_remetente)
        REFERENCES usuarios(id_usuario),

    FOREIGN KEY (id_grupo)
        REFERENCES grupos(id_grupo)
);

---------------------------------------------------
-- VISUALIZAÇÕES
---------------------------------------------------

CREATE TABLE visualizacoes (
    id_mensagem INT,

    id_usuario INT,

    visualizada_em TIMESTAMP NOT NULL,

    PRIMARY KEY (
        id_mensagem,
        id_usuario
    ),

    FOREIGN KEY (id_mensagem)
        REFERENCES mensagens(id_mensagem),

    FOREIGN KEY (id_usuario)
        REFERENCES usuarios(id_usuario)
);