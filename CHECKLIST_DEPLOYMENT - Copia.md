# ✅ CHECKLIST DE DEPLOYMENT

## Phase 1: NGROK (Teste Externo)

### ✅ Tarefas:
- [ ] 1. Download ngrok: https://ngrok.com/download
- [ ] 2. Descompacte em C:\ngrok
- [ ] 3. Registre-se: https://ngrok.com/signup (grátis)
- [ ] 4. Copie seu Auth Token do dashboard
- [ ] 5. Execute no PowerShell (como admin):
```powershell
cd C:\ngrok
.\ngrok.exe config add-authtoken SEU_TOKEN_AQUI
.\ngrok.exe http 8501
```
- [ ] 6. Copie a URL HTTPS gerada: `https://xxxxx.ngrok.io`
- [ ] 7. Teste em outro PC ou celular

**Tempo**: 5 minutos
**Resultado**: App acessível externamente (enquanto ngrok está rodando)

---

## Phase 2: GITHUB + STREAMLIT CLOUD (Produção)

### ✅ Tarefas:

**GITHUB:**
- [ ] 1. Crie repositório: https://github.com/new
  - Nome: `arteq-app`
  - Visibilidade: Public
  - Clique "Create repository"

- [ ] 2. No PowerShell (pasta d:\APP.Py):
```powershell
git config --global user.name "Seu Nome"
git config --global user.email "seu@email.com"
git init
git add .
git commit -m "ARTEQ App - Initial commit"
git remote add origin https://github.com/seu-usuario/arteq-app
git branch -M main
git push -u origin main
```

**STREAMLIT CLOUD:**
- [ ] 3. Vá em: https://streamlit.io/cloud
- [ ] 4. Log in com GitHub
- [ ] 5. Clique "New app"
- [ ] 6. Preencha:
  - Repository: `seu-usuario/arteq-app`
  - Branch: `main`
  - Main file path: `app.py`
- [ ] 7. Clique "Deploy"
- [ ] 8. Aguarde 2-3 minutos
- [ ] 9. Copie URL gerada: `https://seu-app.streamlit.app`

**Tempo**: 30 minutos
**Resultado**: App em produção com URL permanente

---

## Phase 3: SUPABASE (Banco de Dados Persistente)

### ✅ Tarefas:

**CRIAR PROJETO SUPABASE:**
- [ ] 1. Vá em: https://supabase.com
- [ ] 2. Log in ou crie conta (grátis)
- [ ] 3. "Create new project":
  - Name: `arteq`
  - Password: (guardar em lugar seguro!)
  - Region: `Singapore` (perto do Japão)
  - Aguarde inicializar (3-5 min)

**CRIAR BANCO DE DADOS:**
- [ ] 4. Vá em "SQL Editor"
- [ ] 5. "New Query"
- [ ] 6. Copie e execute SQL abaixo:

```sql
CREATE TABLE usuarios (
  id BIGSERIAL PRIMARY KEY,
  nome TEXT UNIQUE NOT NULL,
  perfil TEXT NOT NULL,
  created_at TIMESTAMP DEFAULT NOW()
);

CREATE TABLE confirmacoes (
  id BIGSERIAL PRIMARY KEY,
  nome TEXT NOT NULL,
  status TEXT NOT NULL,
  turno TEXT NOT NULL,
  data_hora TIMESTAMP NOT NULL,
  assento INT NOT NULL,
  onibus INT NOT NULL,
  created_at TIMESTAMP DEFAULT NOW()
);

CREATE INDEX idx_confirmacoes_onibus ON confirmacoes(onibus);
CREATE INDEX idx_confirmacoes_nome ON confirmacoes(nome);
```

**OBTER CREDENCIAIS:**
- [ ] 7. Vá em Settings > API
- [ ] 8. Copie e SALVE (usar em breve):
  - `Project URL` (SUPABASE_URL)
  - `anon public` key (SUPABASE_KEY)

**ATUALIZAR SECRETS LOCAIS:**
- [ ] 9. Edite `.streamlit/secrets.toml` (já criado):
```toml
SUPABASE_URL = "https://seu-project.supabase.co"
SUPABASE_KEY = "sua-anon-key-copiada-do-supabase"
```

**TESTAR LOCALMENTE:**
- [ ] 10. No PowerShell (d:\APP.Py):
```powershell
pip install -r requirements.txt
streamlit run app.py
```
- [ ] 11. Abra app e teste criar usuário + confirmação
- [ ] 12. Verifique no Supabase > Table Editor se dados apareceram

**ATUALIZAR STREAMLIT CLOUD:**
- [ ] 13. Commit e push local changes:
```powershell
git add .
git commit -m "Integração Supabase"
git push origin main
```
- [ ] 14. Vá em Streamlit Cloud > Settings > Secrets
- [ ] 15. Cole o conteúdo de `.streamlit/secrets.toml`
- [ ] 16. Recarregue app (deve fazer deploy automático)

**Tempo**: 1 hora
**Resultado**: Dados persistentes em banco profissional

---

## 🎯 RESULTADO FINAL

Depois de completar tudo:

✅ **NGROK**: App testável externamente (temporário)  
✅ **STREAMLIT CLOUD**: App em produção em `https://seu-app.streamlit.app`  
✅ **SUPABASE**: Dados salvos permanentemente  

### Funcionalidades Garantidas:
- ✅ Dados NÃO são perdidos ao reiniciar
- ✅ URL permanente para compartilhar
- ✅ Acesso de qualquer lugar do mundo
- ✅ Autobackup do Supabase
- ✅ 100% GRÁTIS

---

## 💡 PRÓXIMAS MELHORIAS (Opcional)

- [ ] Domínio customizado (ex: arteq.com.br)
- [ ] SSL/HTTPS certificate
- [ ] Notificações via email/SMS
- [ ] Dashboard de relatórios
- [ ] Integração com Telegram
- [ ] Autenticação com senha

---

## 🆘 TROUBLESHOOTING

**Problema**: Streamlit Cloud mostra erro  
**Solução**: Verifique `.streamlit/config.toml` e `requirements.txt`

**Problema**: Dados não salvam em Supabase  
**Solução**: Verifique se secrets.toml tem as credenciais corretas

**Problema**: Ngrok URL não funciona  
**Solução**: Certifique-se que Streamlit está rodando em `localhost:8501`

**Problema**: Git push falha  
**Solução**: Configure SSH ou HTTPS authentication no GitHub

---

## 📞 Checklist Final

**Antes de chamar "Pronto":**
- [ ] App roda localmente em http://192.168.0.163:8501
- [ ] Ngrok URL funciona externamente (https://xxxxx.ngrok.io)
- [ ] GitHub repo sincronizado
- [ ] Streamlit Cloud deploy bem-sucedido em (https://seu-app.streamlit.app)
- [ ] Supabase credenciais funcionando
- [ ] Dados salvos em Supabase (visto na UI)
- [ ] Streamlit Cloud secrets configurados

Quando TODOS checkbox acima estiverem ✅, seu sistema está pronto para produção! 🚀

