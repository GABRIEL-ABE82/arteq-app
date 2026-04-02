# 🚍 ARTEQ Logística - Sistema de Confirmação de Presença

Sistema de check-in em tempo real para a ARTEQ Logística com painel motorista e monitoramento matriz.

## 📋 Recursos

- ✅ Autenticação de 3 perfis: Matriz, Motorista, Funcionário
- ✅ Confirmação de presença em tempo real (VOU/NÃO VOU)
- ✅ Visualização de ônibus com 12 assentos (4 ônibus)
- ✅ Painel Matriz com estatísticas por ônibus
- ✅ Auto-refresh a cada 2 segundos
- ✅ Responsivo para mobile

---

## 🚀 Deployment Rápido (TESTES)

### **Usando ngrok (para testes rápidos)**
```bash
# 1. Instale ngrok: https://ngrok.com/download
# 2. Registre-se (grátis)
# 3. Execute:
ngrok http 8501

# 4. Copie a URL gerada: https://seu-codigo.ngrok.io
```
**Ideal para**: Testes rápidos, acesso externo temporário

---

## 🏢 Deployment Profissional (PRODUÇÃO)

### **OPÇÃO 1: Streamlit Cloud (Recomendado - GRÁTIS)**

1. **Crie repositório no GitHub**:
```bash
cd d:\APP.Py
git init
git add .
git commit -m "Initial commit"
git remote add origin https://github.com/seu-usuario/arteq-app
git push -u origin main
```

2. **Deploy no Streamlit Cloud**:
   - Vá em: https://streamlit.io/cloud
   - Clique "Deploy an app"
   - Selecione seu repositório e branch
   - Streamlit cria URL automática: `https://seu-app.streamlit.app`

3. **Configurar dados persistentes**:
   - Crie pasta `.streamlit/` no GitHub
   - Arquivo `secrets.toml` para credenciais:
```toml
db_username = "seu_usuario"
db_password = "sua_senha"
```

**Vantagens**:
- Gratuito
- URL permanente
- Auto-deploy ao fazer push
- HTTPS incluído
- Hospedagem profissional

**Desvantagens**:
- Dados JSON salvos localmente (reinicia ao fazer deploy)
- Para banco persistente, precisa integrar com database externo

---

### **OPÇÃO 2: Docker + Cloud (AWS, Google Cloud, Heroku)**

1. **Build docker localmente**:
```bash
cd d:\APP.Py
docker build -t arteq-app .
docker run -p 8501:8501 arteq-app
```

2. **Push para Docker Hub**:
```bash
docker tag arteq-app seu-usuario/arteq-app:latest
docker push seu-usuario/arteq-app:latest
```

3. **Deploy em nuvem**:
   - **Heroku**: `heroku login` → `heroku create arteq-app` → `git push heroku main`
   - **AWS**: ECR + ECS/Fargate
   - **Google Cloud**: Cloud Run
   - **Azure**: Container Instances

---

### **OPÇÃO 3: VPS Linux (Controle Total)**

1. **Alugue VPS** (DigitalOcean, Linode, AWS EC2 - ~$5-10/mês)

2. **SSH e instale**:
```bash
ssh root@seu-vps
apt-get update && apt-get install python3-pip
cd /home/arteq
git clone seu-repositorio
cd seu-repositorio
pip install -r requirements.txt
```

3. **Rode com Gunicorn + Nginx**:
```bash
pip install gunicorn
gunicorn --workers 4 --bind 0.0.0.0:8000 app:app

# Configure Nginx como reverse proxy
```

4. **SSL/HTTPS**:
```bash
apt-get install certbot
certbot certonly --standalone -d seu-dominio.com
```

---

## 💾 Dados Persistentes

Atualmente o app usa **JSON local** (`confirmacoes.json`, `usuarios_arteq.json`).

### **Para produção, recomendo migrar para PostgreSQL/MySQL**:

```python
# Exemplo com SQLite (mais simples para testar):
import sqlite3

def init_db():
    conn = sqlite3.connect('arteq.db')
    c = conn.cursor()
    c.execute('''CREATE TABLE IF NOT EXISTS confirmacoes
                 (nome TEXT, status TEXT, data_hora TEXT, assento INT, onibus INT)''')
    conn.commit()
```

---

## 🔧 Configurações Recomendadas

| Ambiente | Recomendação |
|----------|-------------|
| **Testes** | Ngrok + localhost |
| **Staging** | Streamlit Cloud + GitHub |
| **Produção** | VPS + PostgreSQL + Nginx + SSL |

---

## 📞 Acesso

- **Local**: `http://192.168.0.163:8501`
- **Testes (ngrok)**: `https://seu-codigo.ngrok.io`
- **Produção**: `https://seu-dominio.com`

---

## 📝 Próximos Passos

1. Escolher opção de deployment
2. Nomear domínio (se for produção)
3. Configurar SSL/HTTPS
4. Migrar para banco de dados profissional
5. Configurar backups automáticos

