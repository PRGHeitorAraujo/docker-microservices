# 🐳 Docker: Utilização Prática no Cenário de Microsserviços

Projeto prático desenvolvido como parte do desafio da [DIO](https://www.dio.me/),
demonstrando o uso de **Docker** e **Docker Compose** para construir uma
arquitetura de **microsserviços** simples, porém realista.

> Inspirado na história de Toshiro Shibakita e nas melhores práticas do mercado
> internacional de containers.

---

## 🎯 O que este projeto demonstra

- Como **conteinerizar** aplicações em linguagens diferentes (Node.js e Python)
- Comunicação entre serviços através de uma **rede Docker isolada**
- Uso de um **API Gateway** (nginx) como ponto único de entrada
- **Orquestração** de múltiplos containers com Docker Compose
- **Persistência** de dados com volumes
- **Healthcheck** e ordem de inicialização (`depends_on`)

---

## 🏗️ Arquitetura

```
                       porta 8080
                          │
                          ▼
                  ┌───────────────┐
   Cliente  ───►  │  Gateway      │  (nginx)
                  │  /api/users    │
                  │  /api/products │
                  └───────┬───────┘
              ┌───────────┴────────────┐
              ▼                        ▼
     ┌─────────────────┐     ┌──────────────────┐
     │  users-service  │     │ products-service │
     │   (Node.js)     │     │    (Python)      │
     └────────┬────────┘     └────────┬─────────┘
              └────────────┬──────────┘
                           ▼
                  ┌─────────────────┐
                  │   PostgreSQL    │
                  │ usersdb /        │
                  │ productsdb       │
                  └─────────────────┘
```

Os serviços **não** expõem portas para o mundo externo — apenas o gateway é
acessível. Toda a comunicação interna acontece pela rede `backend`, onde cada
container é alcançável pelo seu nome (DNS interno do Docker).

---

## 📦 Estrutura de pastas

```
docker-microservices/
├── docker-compose.yml          # orquestra todos os containers
├── database/
│   └── init.sql                # cria as databases e tabelas iniciais
├── gateway/
│   └── nginx.conf              # configuração do reverse proxy
├── users-service/              # microsserviço em Node.js/Express
│   ├── server.js
│   ├── package.json
│   └── Dockerfile
└── products-service/           # microsserviço em Python/Flask
    ├── app.py
    ├── requirements.txt
    └── Dockerfile
```

---

## 🚀 Como executar

### Pré-requisitos
- [Docker](https://docs.docker.com/get-docker/)
- [Docker Compose](https://docs.docker.com/compose/) (já vem incluso no Docker Desktop)

### Subir o ambiente

```bash
# Na raiz do projeto, faz o build das imagens e sobe tudo
docker compose up --build
```

Aguarde até ver os serviços rodando. Para subir em segundo plano use `-d`:

```bash
docker compose up --build -d
```

### Derrubar o ambiente

```bash
docker compose down

# para apagar também os dados do banco (volume):
docker compose down -v
```

---

## 🧪 Testando os endpoints

Com o ambiente no ar, tudo passa pelo gateway em `http://localhost:8080`.

**Verificar se está vivo:**
```bash
curl http://localhost:8080/api/users/health
curl http://localhost:8080/api/products/health
```

**Listar usuários e produtos:**
```bash
curl http://localhost:8080/api/users/
curl http://localhost:8080/api/products/
```

**Buscar por id:**
```bash
curl http://localhost:8080/api/users/1
curl http://localhost:8080/api/products/1
```

**Criar um usuário:**
```bash
curl -X POST http://localhost:8080/api/users/ \
  -H "Content-Type: application/json" \
  -d '{"name": "Novo Usuário", "email": "novo@exemplo.com"}'
```

**Criar um produto:**
```bash
curl -X POST http://localhost:8080/api/products/ \
  -H "Content-Type: application/json" \
  -d '{"name": "Mouse Gamer", "price": 199.90}'
```

---

## 🔍 Conceitos importantes (anotações de estudo)

| Conceito | O que é | Onde aparece no projeto |
|---|---|---|
| **Imagem** | Modelo imutável a partir do qual containers são criados | `Dockerfile` de cada serviço |
| **Container** | Instância em execução de uma imagem | cada serviço subindo no compose |
| **Volume** | Armazenamento que persiste fora do ciclo de vida do container | `pgdata` no Postgres |
| **Rede** | Permite que containers conversem entre si por nome | rede `backend` |
| **Docker Compose** | Define e orquestra vários containers em um arquivo só | `docker-compose.yml` |
| **API Gateway** | Ponto único de entrada que roteia para os serviços | `gateway` (nginx) |
| **Healthcheck** | Verifica se um serviço está saudável | `db` e endpoints `/health` |

### Por que microsserviços diferentes em linguagens diferentes?
Para deixar claro um dos maiores benefícios dessa arquitetura: cada serviço é
**independente**. O time de "users" pode usar Node.js e o de "products" pode
usar Python, e mesmo assim eles funcionam juntos, pois conversam por HTTP —
não por código compartilhado.

---

## ☁️ Próximos passos (evoluções sugeridas)

- [ ] Adicionar um serviço de **cache** com Redis
- [ ] Criar um banco **separado por serviço** (padrão *database per service* completo)
- [ ] Adicionar **variáveis em um arquivo `.env`** em vez de chumbar no compose
- [ ] Publicar as imagens no **Docker Hub**
- [ ] Fazer o **deploy na AWS** (ECS ou uma EC2 com Docker)

---

## 📚 Tecnologias utilizadas

- Docker & Docker Compose
- Node.js (Express)
- Python (Flask + Gunicorn)
- PostgreSQL
- nginx

---

Feito como parte do desafio de projeto da DIO. Sinta-se livre para dar um *fork*
e evoluir! 🚀
