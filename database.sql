-- QUESTÃO 1 - Criação das tabelas
CREATE TABLE departamento (
    id_departamento SERIAL PRIMARY KEY,
    nome_departamento VARCHAR(100) NOT NULL
);

CREATE TABLE funcionarios (
    id_funcionario SERIAL PRIMARY KEY,
    nome_funcionario VARCHAR(100) NOT NULL,
    cargo VARCHAR(50) NOT NULL,
    salario NUMERIC(10,2) NOT NULL,
    id_departamento INT NOT NULL REFERENCES departamento(id_departamento)
);

CREATE TABLE projetos (
    id_projeto SERIAL PRIMARY KEY,
    nome_projeto VARCHAR(100) NOT NULL,
    descricao TEXT,
    id_departamento INT NOT NULL REFERENCES departamento(id_departamento)
);

CREATE TABLE log_projetos (
    id_log SERIAL PRIMARY KEY,
    id_projeto INT NOT NULL REFERENCES projetos(id_projeto),
    operacao VARCHAR(50) NOT NULL,
    data_operacao TIMESTAMP NOT NULL
);

-- Criação de usuário
CREATE USER vinicius WITH PASSWORD '123456';
GRANT SELECT ON ALL TABLES IN SCHEMA public TO vinicius;

-- QUESTÃO 2 - Função e Trigger
CREATE OR REPLACE FUNCTION trigger_log_projetos()
RETURNS TRIGGER AS $$
BEGIN
    INSERT INTO log_projetos (id_projeto, operacao, data_operacao)
    VALUES (NEW.id_projeto, 'INSERT', NOW());
    RETURN NEW;
END;
$$ LANGUAGE plpgsql;

CREATE TRIGGER trg_log_projetos
AFTER INSERT ON projetos
FOR EACH ROW
EXECUTE FUNCTION trigger_log_projetos();

-- QUESTÃO 3 - View
CREATE OR REPLACE VIEW vw_funcionario_projetos AS
SELECT
    f.nome_funcionario,
    f.cargo,
    d.nome_departamento,
    p.nome_projeto,
    p.descricao
FROM funcionarios f
JOIN departamento d ON f.id_departamento = d.id_departamento
JOIN projetos p ON p.id_departamento = d.id_departamento;
