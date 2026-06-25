# Imagem base enxuta com Node.js
FROM node:20-alpine

# Pasta de trabalho dentro do container
WORKDIR /app

# Copia só os manifests primeiro para aproveitar o cache de camadas:
# se o código mudar mas as dependências não, o npm install não roda de novo.
COPY package*.json ./
RUN npm install --omit=dev

# Agora copia o restante do código
COPY . .

# Porta que o serviço expõe
EXPOSE 3000

# Comando que sobe a aplicação
CMD ["npm", "start"]
