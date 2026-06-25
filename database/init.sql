-- Cria uma database separada para cada microsserviço.
-- (No mundo real, cada serviço costuma ter seu PRÓPRIO banco — o
--  padrão "database per service". Aqui usamos uma instância só do
--  Postgres com duas databases para simplificar o ambiente local.)

CREATE DATABASE usersdb;
CREATE DATABASE productsdb;

-- ===== Tabela de usuários =====
\c usersdb;

CREATE TABLE users (
    id    SERIAL PRIMARY KEY,
    name  VARCHAR(120) NOT NULL,
    email VARCHAR(120) NOT NULL UNIQUE
);

INSERT INTO users (name, email) VALUES
    ('Toshiro Shibakita', 'toshiro@exemplo.com'),
    ('Maria Souza',       'maria@exemplo.com');

-- ===== Tabela de produtos =====
\c productsdb;

CREATE TABLE products (
    id    SERIAL PRIMARY KEY,
    name  VARCHAR(120) NOT NULL,
    price NUMERIC(10,2) NOT NULL
);

INSERT INTO products (name, price) VALUES
    ('Teclado Mecânico', 250.00),
    ('Monitor 27"',      1200.00);
