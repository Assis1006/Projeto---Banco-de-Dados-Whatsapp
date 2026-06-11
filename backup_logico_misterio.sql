DROP SCHEMA IF EXISTS misterio_whatsapp CASCADE;

CREATE SCHEMA misterio_whatsapp;
SET search_path TO misterio_whatsapp;


CREATE TABLE usuarios (
    id_usuario INT PRIMARY KEY,
    numero_telefone VARCHAR(20) NOT NULL UNIQUE,
    nome_perfil VARCHAR(100) NOT NULL
);


CREATE TABLE contatos (
    id_usuario INT,
    id_contato INT,
    nome_salvo VARCHAR(100) NOT NULL,

    PRIMARY KEY (id_usuario, id_contato),
    FOREIGN KEY (id_usuario) REFERENCES usuarios(id_usuario),
    FOREIGN KEY (id_contato) REFERENCES usuarios(id_usuario)
);


CREATE TABLE grupos (
    id_grupo INT PRIMARY KEY,
    nome_grupo VARCHAR(100) NOT NULL,
    id_criador INT,
    FOREIGN KEY (id_criador) REFERENCES usuarios(id_usuario)
);


CREATE TABLE participantes_grupo (
    id_grupo INT,
    id_usuario INT,
    cargo VARCHAR(20) DEFAULT 'MEMBRO',
    data_entrada TIMESTAMP NOT NULL,
    data_saida TIMESTAMP NULL,

    PRIMARY KEY (id_grupo, id_usuario, data_entrada),
    FOREIGN KEY (id_grupo) REFERENCES grupos(id_grupo),
    FOREIGN KEY (id_usuario) REFERENCES usuarios(id_usuario)
);


CREATE TABLE eventos_grupo (
    id_evento INT PRIMARY KEY,
    id_grupo INT NOT NULL,
    id_usuario_alvo INT NOT NULL,
    id_usuario_executor INT NOT NULL,
    tipo_evento VARCHAR(30) NOT NULL,
    ocorrido_em TIMESTAMP NOT NULL,

    FOREIGN KEY (id_grupo) REFERENCES grupos(id_grupo),
    FOREIGN KEY (id_usuario_alvo) REFERENCES usuarios(id_usuario),
    FOREIGN KEY (id_usuario_executor) REFERENCES usuarios(id_usuario)
);


CREATE TABLE mensagens (
    id_mensagem INT PRIMARY KEY,
    id_remetente INT NOT NULL,
    id_grupo INT NULL,
    id_conversa_privada INT NULL,
    texto_conteudo TEXT,
    tipo_mensagem VARCHAR(20) NOT NULL,
    enviada_em TIMESTAMP NOT NULL,

    FOREIGN KEY (id_remetente) REFERENCES usuarios(id_usuario),
    FOREIGN KEY (id_grupo) REFERENCES grupos(id_grupo)
);


CREATE TABLE visualizacoes (
    id_mensagem INT,
    id_usuario INT,
    visualizada_em TIMESTAMP NOT NULL,

    PRIMARY KEY (id_mensagem, id_usuario),
    FOREIGN KEY (id_mensagem) REFERENCES mensagens(id_mensagem),
    FOREIGN KEY (id_usuario) REFERENCES usuarios(id_usuario)
);


INSERT INTO usuarios (id_usuario, numero_telefone, nome_perfil) VALUES
(1,  '+55 21 90000-0001', 'Alice'),
(2,  '+55 21 90000-0002', 'Bruno'),
(3,  '+55 21 90000-0003', 'Caio'),
(4,  '+55 21 90000-0004', 'Prof. Henrique'),
(5,  '+55 21 90000-0005', 'Mariana'),
(6,  '+55 21 90000-0006', 'Lucas'),
(7,  '+55 21 90000-0007', 'Fernanda'),
(8,  '+55 21 90000-0008', 'João'),
(9,  '+55 21 90000-0009', 'Patrícia'),
(10, '+55 21 90000-0010', 'Rafael'),
(11, '+55 21 90000-0011', 'Sofia'),
(12, '+55 21 90000-0012', 'Daniel'),
(13, '+55 21 90000-0013', 'Carla'),
(14, '+55 21 90000-0014', 'Thiago'),
(15, '+55 21 90000-0015', 'Juliana'),
(16, '+55 21 90000-0016', 'Eduardo'),
(17, '+55 21 90000-0017', 'Larissa'),
(18, '+55 21 90000-0018', 'Pedro'),
(19, '+55 21 90000-0019', 'Beatriz'),
(20, '+55 21 90000-0020', 'Gustavo'),
(21, '+55 21 90000-0021', 'Amanda'),
(22, '+55 21 90000-0022', 'Felipe'),
(23, '+55 21 90000-0023', 'Renata'),
(24, '+55 21 90000-0024', 'Marcelo'),
(25, '+55 21 90000-0025', 'Bruna'),
(26, '+55 21 90000-0026', 'Diego'),
(27, '+55 21 90000-0027', 'Isabela'),
(28, '+55 21 90000-0028', 'Vinicius'),
(29, '+55 21 90000-0029', 'Camila'),
(30, '+55 21 90000-0030', 'Larissa Labs'),
(99, '+55 21 98888-1234', 'Contato Desconhecido');


INSERT INTO contatos (id_usuario, id_contato, nome_salvo) VALUES
(3, 99, 'Contato Antigo - Meu'),
(2, 5, 'Mariana Trabalho'),
(2, 3, 'Caio'),
(3, 2, 'Bruno'),
(1, 3, 'Caio'),
(4, 2, 'Bruno'),
(5, 3, 'Caio'),
(6, 99, 'Número Suspeito'),
(7, 10, 'Rafael'),
(8, 12, 'Daniel'),
(9, 3, 'Caio'),
(10, 99, 'Desconhecido'),
(11, 1, 'Alice'),
(12, 3, 'Caio'),
(13, 2, 'Bruno'),
(14, 99, 'Spam'),
(15, 3, 'Caio'),
(16, 2, 'Bruno'),
(17, 99, '???'),
(18, 1, 'Alice'),
(19, 3, 'Caio'),
(20, 2, 'Bruno'),
(21, 99, 'Contato estranho'),
(22, 3, 'Caio'),
(23, 2, 'Bruno'),
(24, 1, 'Alice'),
(25, 99, 'Desconhecido'),
(26, 3, 'Caio'),
(27, 2, 'Bruno'),
(28, 99, 'Número novo'),
(29, 3, 'Caio'),
(30, 2, 'Bruno');


INSERT INTO grupos (id_grupo, nome_grupo, id_criador) VALUES
(1, 'Laboratório Bioinfo', 4),
(2, 'Pesquisa IA', 4),
(3, 'Projeto Genoma', 1);


INSERT INTO participantes_grupo (id_grupo, id_usuario, cargo, data_entrada, data_saida) VALUES
(1, 1, 'MEMBRO', '2026-01-10 00:00:00', NULL),
(1, 2, 'ADMIN',  '2026-01-10 00:00:00', NULL),
(1, 3, 'MEMBRO', '2026-01-10 00:00:00', NULL),
(1, 4, 'ADMIN',  '2026-01-01 00:00:00', NULL),
(1, 5, 'MEMBRO', '2026-01-12 00:00:00', NULL),
(1, 6, 'MEMBRO', '2026-01-12 00:00:00', NULL),
(1, 7, 'MEMBRO', '2026-01-12 00:00:00', NULL),
(1, 8, 'MEMBRO', '2026-01-12 00:00:00', NULL),
(1, 9, 'MEMBRO', '2026-01-12 00:00:00', NULL),
(1, 10, 'MEMBRO','2026-01-12 00:00:00', NULL),
(1, 99, 'MEMBRO','2026-05-15 02:14:00', '2026-05-15 02:25:00');



INSERT INTO eventos_grupo (id_evento, id_grupo, id_usuario_alvo, id_usuario_executor, tipo_evento, ocorrido_em) VALUES
(1, 1, 99, 2, 'ADICIONOU', '2026-05-15 02:14:00'),
(2, 1, 99, 2, 'REMOVEU',   '2026-05-15 02:25:00'),
(3, 1, 5,  2, 'ADICIONOU', '2026-02-10 10:00:00'),
(4, 1, 6,  2, 'ADICIONOU', '2026-02-10 10:01:00'),
(5, 1, 7,  2, 'ADICIONOU', '2026-02-10 10:02:00'),
(6, 1, 8,  2, 'ADICIONOU', '2026-02-10 10:03:00'),
(7, 1, 9,  2, 'ADICIONOU', '2026-02-10 10:04:00'),
(8, 1, 10, 2, 'ADICIONOU', '2026-02-10 10:05:00'),
(9, 1, 3,  4, 'PROMOVEU',  '2026-01-15 12:00:00'),
(10,1, 2,  4, 'PROMOVEU',  '2026-01-15 12:01:00');


INSERT INTO mensagens (id_mensagem, id_remetente, id_grupo, id_conversa_privada, texto_conteudo, tipo_mensagem, enviada_em) VALUES
(1,  1, 1,    NULL, 'Início do projeto de patente', 'TEXTO',  '2026-05-14 23:00:00'),
(2,  2, 1,    NULL, 'Reunião amanhã cedo',          'TEXTO',  '2026-05-14 23:01:00'),
(3,  3, 1,    NULL, 'Dados estão prontos',          'TEXTO',  '2026-05-14 23:02:00'),
(4,  99, 1,   NULL, 'IMG_PATENTE_1',                'IMAGEM', '2026-05-15 02:15:00'),
(5,  99, 1,   NULL, 'IMG_CODIGO_1',                 'IMAGEM', '2026-05-15 02:16:00'),
(6,  1, 1,    NULL, 'Boa noite pessoal',            'TEXTO',  '2026-05-15 01:00:00'),
(7,  2, 1,    NULL, 'Tudo certo aqui',              'TEXTO',  '2026-05-15 01:01:00'),
(8,  3, NULL, 500,  'Adiciona ele no grupo',        'TEXTO',  '2026-05-15 01:50:00'),
(9,  2, NULL, 500,  'Isso vai dar problema',        'TEXTO',  '2026-05-15 01:51:00'),
(10, 3, NULL, 500,  'Faça isso agora',              'TEXTO',  '2026-05-15 01:52:00'),
(11, 4, 1,    NULL, 'Projeto sensível',             'TEXTO',  '2026-05-14 22:00:00'),
(12, 5, 1,    NULL, 'Ok',                           'TEXTO',  '2026-05-14 22:10:00'),
(13, 6, 1,    NULL, 'ok',                           'TEXTO',  '2026-05-14 22:11:00'),
(14, 7, 1,    NULL, 'ok',                           'TEXTO',  '2026-05-14 22:12:00'),
(15, 8, 1,    NULL, 'ok',                           'TEXTO',  '2026-05-14 22:13:00'),
(16, 9, 1,    NULL, 'ok',                           'TEXTO',  '2026-05-14 22:14:00'),
(17, 10, 1,   NULL, 'ok',                           'TEXTO',  '2026-05-14 22:15:00'),
(18, 99, 1,   NULL, 'IMG_PATENTE_2',                'IMAGEM', '2026-05-15 02:17:00'),
(19, 99, 1,   NULL, 'IMG_CODIGO_2',                 'IMAGEM', '2026-05-15 02:18:00');


INSERT INTO visualizacoes (id_mensagem, id_usuario, visualizada_em) VALUES
(4,  99, '2026-05-15 02:15:30'),
(5,  99, '2026-05-15 02:16:10'),
(18, 99, '2026-05-15 02:17:10'),
(19, 99, '2026-05-15 02:18:10'),
(1,  1,  '2026-05-14 23:05:00'),
(2,  2,  '2026-05-14 23:06:00'),
(3,  3,  '2026-05-14 23:07:00');