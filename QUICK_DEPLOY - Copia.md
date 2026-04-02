# 🚀 QUICK START - Deploy Externo

## TESTES RÁPIDOS (5 minutos)

### **Opção A: Ngrok (Mais Fácil)**
```powershell
# 1. Download: https://ngrok.com/download
# 2. Descompacte e adicione ao PATH
# 3. Registre-se em https://ngrok.com (grátis)

# 4. Abra PowerShell no diretório d:\APP.Py
ngrok config add-authtoken SEU_TOKEN

# 5. Inicie ngrok
ngrok http 8501

# 6. Copie a URL (ex: https://abc123.ngrok.io)
# 7. Compartilhe com qualquer pessoa acessar por celular/outro PC
```

---

## PRODUÇÃO (1 hora de configuração)

### **Opção B: Streamlit Cloud (RECOMENDADO)**

**PASSO 1: GitHub**
```powershell
cd d:\APP.Py

# Se não tem git instalado, instale: https://git-scm.com
git init
git add .
git commit -m "Initial ARTEQ app commit"

# Crie repositório em https://github.com/new
# Depois:
git remote add origin https://github.com/seu-usuario/arteq-app
git branch -M main
git push -u origin main
```

**PASSO 2: Deploy**
1. Vá em https://streamlit.io/cloud
2. Clique em "Deploy an app"
3. Coloque: `seu-usuario/arteq-app` como repo
4. Escolha branch: `main`
5. Clique "Deploy"
6. Streamlit cria URL: `https://seu-app.streamlit.app`

**PRONTO!** ✅ Seu app está online e acessível de qualquer lugar!

---

## ⚠️ IMPORTANTE: Dados Persistentes

**Problema**: Dados JSON são perdidos ao fazer deploy/reiniciar.

**Solução 1** (Rápida - Para testes):
- Use Streamlit Secrets para salvar dados em arquivo`.streamlit/secrets.toml`

**Solução 2** (Profissional - Produção):
- Integre com banco de dados externo (Supabase, Firebase, etc.)

### Usar Supabase + Streamlit:

```bash
pip install supabase-py
```

```python
from supabase import create_client, Client

supabase: Client = create_client(SUPABASE_URL, SUPABASE_KEY)

# Salvar confirmação
supabase.table("confirmacoes").insert({
    "nome": nome,
    "status": status,
    "onibus": onibus
}).execute()

# Carregar confirmações
data = supabase.table("confirmacoes").select("*").execute()
```

---

## 📊 Comparação Rápida

| Aspecto | Ngrok | Streamlit Cloud | Docker + VPS |
|--------|-------|----------------|------------|
| **Custo** | Grátis | Grátis | $5-50/mês |
| **Tempo Setup** | 5 min | 30 min | 1-2 horas |
| **URL** | Muda ao reiniciar | Permanente | Permanente |
| **Dados** | Locais | Locais (perdidos ao restart) | Banco externo |
| **Ideal para** | Testes rápidos | MVP/Produção simples | Produção robusta |

---

## 📱 Testar em Celular

### Via ngrok:
```
Abra em qualquer celular: https://seu-codigo.ngrok.io
```

### Via Streamlit Cloud:
```
Abra em qualquer celular: https://seu-app.streamlit.app
```

### Via rede local (já funciona):
```
192.168.0.163:8501
```

---

## ✅ Próximo Passo?

Qual opção você prefere?
1. **Ngrok** - Para testes agora mesmo
2. **Streamlit Cloud** - Para produção profissional
3. **Docker** - Para controle total

Posso ajudar com qualquer uma! 🚀
