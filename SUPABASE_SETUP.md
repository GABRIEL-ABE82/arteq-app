# 🔄 Integração com Supabase (Dados Persistentes)

Para produção profissional, seu app precisa um banco de dados externo.
**Supabase** é a melhor opção: Postgres grátis, simples de usar.

## SETUP SUPABASE (10 minutos)

1. **Crie conta**: https://supabase.com (grátis)
2. **Novo projeto**: "Create a new project"
3. **Espere inicializar** (2-3 minutos)
4. **Copie credenciais**:
   - Schema > SQL Editor
   - Execute este SQL:

```sql
-- Tabela de usuários
CREATE TABLE usuarios (
  id BIGSERIAL PRIMARY KEY,
  nome TEXT UNIQUE NOT NULL,
  perfil TEXT NOT NULL,
  created_at TIMESTAMP DEFAULT NOW()
);

-- Tabela de confirmações
CREATE TABLE confirmacoes (
  id BIGSERIAL PRIMARY KEY,
  nome TEXT NOT NULL REFERENCES usuarios(nome),
  status TEXT NOT NULL,
  turno TEXT NOT NULL,
  data_hora TIMESTAMP NOT NULL,
  assento INT NOT NULL,
  onibus INT NOT NULL,
  created_at TIMESTAMP DEFAULT NOW()
);

-- Criar indexes para performance
CREATE INDEX idx_confirmacoes_onibus ON confirmacoes(onibus);
CREATE INDEX idx_confirmacoes_status ON confirmacoes(status);
```

5. **Copie as credenciais** (Settings > API):
   - SUPABASE_URL
   - SUPABASE_KEY (anon key)

---

## INTEGRAR COM APP

Adicione ao `requirements.txt`:
```
supabase-py==0.5.2
python-dotenv==1.0.0
```

Crie `.streamlit/secrets.toml`:
```toml
SUPABASE_URL = "https://seu-project.supabase.co"
SUPABASE_KEY = "sua-anon-key"
```

Atualize `app.py`:

```python
from supabase import create_client, Client
import os

# Inicialize Supabase
@st.cache_resource
def init_supabase():
    return create_client(
        st.secrets["SUPABASE_URL"],
        st.secrets["SUPABASE_KEY"]
    )

supabase = init_supabase()

# Substituir carregar_usuarios() por:
def carregar_usuarios():
    data = supabase.table("usuarios").select("*").execute()
    return {row["nome"]: row["perfil"] for row in data.data}

# Substituir salvar_usuario() por:
def salvar_usuario(nome, perfil):
    try:
        supabase.table("usuarios").insert({"nome": nome, "perfil": perfil}).execute()
        return True
    except:
        return False

# Substituir carregar_confirmacoes() por:
def carregar_confirmacoes():
    data = supabase.table("confirmacoes").select("*").execute()
    return {row["nome"]: {
        "status": row["status"],
        "turno": row["turno"],
        "data_hora": row["data_hora"],
        "assento": row["assento"],
        "onibus": row["onibus"]
    } for row in data.data}

# Substituir salvar_confirmacao() por:
def salvar_confirmacao(nome, status):
    try:
        supabase.table("confirmacoes").insert({
            "nome": nome,
            "status": status,
            "turno": turno,
            "data_hora": datetime.now(fuso_japao).isoformat(),
            "assento": obter_proximo_assento(),
            "onibus": obter_proximo_onibus()
        }).execute()
        return True
    except:
        return False
```

---

## DEPLOY NO STREAMLIT CLOUD

1. Commit no GitHub
2. No Streamlit Cloud > Settings > Secrets
3. Copie conteúdo de `.streamlit/secrets.toml`
4. Cole na interface de Secrets do Streamlit

**PRONTO!** Dados agora persistem! ✅

---

## BACKUP + SECURITY

No Supabase:
- **Backups**: Automáticos diários (Settings > Backups)
- **RLS** (Row Level Security): Ative para segurança
- **CORS**: Já configurado para Streamlit Cloud

---

## Alternativa Rápida: Firebase

```python
import firebase_admin
from firebase_admin import db

firebase_admin.initialize_app(options={
    'databaseURL': 'https://seu-projeto.firebaseio.com'
})

# Usar como dict normal
ref = db.reference('confirmacoes')
ref.set({"nome": {"status": "VOU"}})
```

---

Quer que eu integre Supabase no código?
