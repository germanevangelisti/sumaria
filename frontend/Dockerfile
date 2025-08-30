FROM node:20-slim

WORKDIR /app

# Install dependencies
COPY package.json package-lock.json* ./
RUN npm install

# Copy application
COPY . .

# Start development server
CMD ["npm", "run", "dev", "--", "--host"]
