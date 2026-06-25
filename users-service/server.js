const express = require('express');
const { Pool } = require('pg');

const app = express();
app.use(express.json());

// Conexão com o Postgres. Os valores vêm de variáveis de ambiente
// definidas no docker-compose.yml — nunca chumbe credenciais no código.
const pool = new Pool({
  host:     process.env.DB_HOST     || 'db',
  port:     process.env.DB_PORT     || 5432,
  user:     process.env.DB_USER     || 'admin',
  password: process.env.DB_PASSWORD || 'admin123',
  database: process.env.DB_NAME     || 'usersdb',
});

// Healthcheck — usado pelo gateway/orquestrador para saber se o serviço está vivo.
app.get('/health', (req, res) => {
  res.json({ status: 'ok', service: 'users' });
});

// Lista todos os usuários
app.get('/', async (req, res) => {
  try {
    const result = await pool.query('SELECT * FROM users ORDER BY id');
    res.json(result.rows);
  } catch (err) {
    res.status(500).json({ error: err.message });
  }
});

// Busca um usuário por id
app.get('/:id', async (req, res) => {
  try {
    const result = await pool.query('SELECT * FROM users WHERE id = $1', [req.params.id]);
    if (result.rows.length === 0) {
      return res.status(404).json({ error: 'Usuário não encontrado' });
    }
    res.json(result.rows[0]);
  } catch (err) {
    res.status(500).json({ error: err.message });
  }
});

// Cria um novo usuário
app.post('/', async (req, res) => {
  const { name, email } = req.body;
  if (!name || !email) {
    return res.status(400).json({ error: 'Os campos "name" e "email" são obrigatórios' });
  }
  try {
    const result = await pool.query(
      'INSERT INTO users (name, email) VALUES ($1, $2) RETURNING *',
      [name, email]
    );
    res.status(201).json(result.rows[0]);
  } catch (err) {
    res.status(500).json({ error: err.message });
  }
});

const PORT = process.env.PORT || 3000;
app.listen(PORT, () => console.log(`✅ users-service rodando na porta ${PORT}`));
