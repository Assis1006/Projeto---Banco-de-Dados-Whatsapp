-- SEM INDICES --
-- Garante que o índice não existe para o teste base
DROP INDEX IF EXISTS idx_participantes_data;

-- Executa a busca e analisa o custo (Sequential Scan esperado)
EXPLAIN ANALYZE
SELECT u.nome_perfil, pg.data_entrada, pg.data_saida
FROM participantes_grupo pg
JOIN usuarios u ON u.id_usuario = pg.id_usuario
WHERE pg.data_entrada >= '2026-05-15 01:00:00' 
  AND pg.data_entrada <= '2026-05-15 03:00:00';


-- COM INDICES -- 
-- Cria o índice de tempo
CREATE INDEX idx_participantes_data ON participantes_grupo(data_entrada);

-- Força o uso do índice (apenas para fins de demonstração/teste)
SET enable_seqscan = off;

-- Executa a mesma busca para comparar o tempo (Index Scan esperado)
EXPLAIN ANALYZE
SELECT u.nome_perfil, pg.data_entrada, pg.data_saida
FROM participantes_grupo pg
JOIN usuarios u ON u.id_usuario = pg.id_usuario
WHERE pg.data_entrada >= '2026-05-15 01:00:00' 
  AND pg.data_entrada <= '2026-05-15 03:00:00';

-- Restaura o comportamento padrão do banco (MUITO IMPORTANTE)
SET enable_seqscan = on;