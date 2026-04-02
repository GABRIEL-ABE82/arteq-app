import streamlit as st
import json
import os
import time
from datetime import datetime
import pytz

# --- BANCO DE DADOS DE USUÁRIOS (JSON) ---
def carregar_usuarios():
    if os.path.exists('usuarios_arteq.json'):
        with open('usuarios_arteq.json', 'r', encoding='utf-8') as f:
            return json.load(f)
    return {}

def salvar_usuario(nome, perfil):
    usuarios = carregar_usuarios()
    if nome not in usuarios:
        usuarios[nome] = perfil
        with open('usuarios_arteq.json', 'w', encoding='utf-8') as f:
            json.dump(usuarios, f, ensure_ascii=False, indent=4)
        return True
    return False

# --- FUNÇÕES DE CONFIRMAÇÃO DE PRESENÇA ---
def carregar_confirmacoes():
    if os.path.exists('confirmacoes.json'):
        with open('confirmacoes.json', 'r', encoding='utf-8') as f:
            return json.load(f)
    return {}

def obter_proximo_assento():
    """Atribui o próximo assento disponível (máximo 12)"""
    confirmacoes = carregar_confirmacoes()
    assentos_ocupados = set()
    
    for pessoa, dados in confirmacoes.items():
        if "assento" in dados:
            assentos_ocupados.add(dados["assento"])
    
    for assento in range(1, 13):  # 12 assentos no máximo
        if assento not in assentos_ocupados:
            return assento
    return None

def obter_proximo_onibus():
    """Atribui o próximo ônibus (rotaciona entre 1-4)"""
    confirmacoes = carregar_confirmacoes()
    if not confirmacoes:
        return 1
    
    # Conta confirmações por ônibus
    onibus_count = {1: 0, 2: 0, 3: 0, 4: 0}
    for pessoa, dados in confirmacoes.items():
        onibus = dados.get("onibus", 1)
        if onibus in onibus_count:
            onibus_count[onibus] += 1
    
    # Retorna o ônibus com menos pessoas
    return min(onibus_count, key=onibus_count.get)

def contar_por_onibus():
    """Retorna contagem de VOU/NÃO VOU por ônibus"""
    confirmacoes = carregar_confirmacoes()
    stats = {
        1: {"vou": 0, "nao_vou": 0},
        2: {"vou": 0, "nao_vou": 0},
        3: {"vou": 0, "nao_vou": 0},
        4: {"vou": 0, "nao_vou": 0}
    }
    
    for pessoa, dados in confirmacoes.items():
        onibus = dados.get("onibus", 1)
        status = dados.get("status", "NÃO VOU")
        
        if onibus in stats:
            if status == "VOU":
                stats[onibus]["vou"] += 1
            else:
                stats[onibus]["nao_vou"] += 1
    
    return stats

def obter_funcionarios_por_onibus(num_onibus):
    """Retorna listas de funcionários confirmados, recusados e não confirmados para um ônibus"""
    usuarios = carregar_usuarios()
    confirmacoes = carregar_confirmacoes()
    
    # Filtrar apenas funcionários
    funcionarios = [nome for nome, perfil in usuarios.items() if perfil == "Funcionario"]
    
    confirmados = []
    recusados = []
    nao_confirmados = []
    
    for func in funcionarios:
        if func in confirmacoes:
            if confirmacoes[func].get("onibus") == num_onibus:
                if confirmacoes[func].get("status") == "VOU":
                    confirmados.append(func)
                else:
                    recusados.append(func)
        else:
            nao_confirmados.append(func)
    
    return {
        "confirmados": sorted(confirmados),
        "recusados": sorted(recusados),
        "nao_confirmados": sorted(nao_confirmados)
    }

def extrair_ultimo_sobrenome(nome):
    """Extrai apenas o último sobrenome (última palavra após espaço)"""
    partes = nome.strip().split()
    if len(partes) > 0:
        sobrenome = partes[-1].upper()  # Última parte em MAIÚSCULAS
        return sobrenome if len(sobrenome) <= 10 else sobrenome[:10]  # Máx 10 caracteres
    return nome.upper()

def salvar_confirmacao(nome, status):
    confirmacoes = carregar_confirmacoes()
    assento = obter_proximo_assento()
    onibus = obter_proximo_onibus()
    
    confirmacoes[nome] = {
        "status": status,
        "turno": turno,
        "data_hora": datetime.now(fuso_japao).strftime("%d/%m/%Y %H:%M"),
        "assento": assento,
        "onibus": onibus
    }
    with open('confirmacoes.json', 'w', encoding='utf-8') as f:
        json.dump(confirmacoes, f, ensure_ascii=False, indent=4)
    return True

# --- CONFIGURAÇÕES DE TURNO (Okazaki, Japan) ---
fuso_japao = pytz.timezone('Asia/Tokyo')
hora = datetime.now(fuso_japao).hour
turno = "DIA" if 5 <= hora < 17 else "NOITE"

# --- INTERFACE PRINCIPAL ---
st.set_page_config(page_title="ARTEQ Logística", layout="wide", initial_sidebar_state="collapsed")

# CSS customizado - Otimizado para Mobile
st.markdown("""
    <style>
    /* Remover margens e padding padrão */
    .main {
        padding-top: 0.25rem !important;
        padding-bottom: 0.25rem !important;
    }
    .block-container {
        padding-top: 0.25rem !important;
        padding-bottom: 0.25rem !important;
        max-width: 100% !important;
    }
    h1, h2, h3, h4, h5, h6 {
        margin-top: 0 !important;
        margin-bottom: 0.2rem !important;
        font-size: 1rem !important;
    }
    p, span {
        margin: 0 !important;
        font-size: 0.9rem !important;
    }
    [data-testid="stMetricValue"] {
        font-size: 1.2rem !important;
    }
    [data-testid="stMetricLabel"] {
        font-size: 0.7rem !important;
    }
    .stButton > button {
        padding: 0.3rem 0.5rem !important;
        font-size: 0.85rem !important;
        height: auto !important;
        margin-bottom: 0.1rem !important;
    }
    hr {
        margin: 0.2rem 0 !important;
    }
    [data-testid="stExpander"] {
        margin: 0 !important;
    }
    </style>
""", unsafe_allow_html=True)

if 'perfil_selecionado' not in st.session_state:
    st.session_state.perfil_selecionado = None
if 'usuario_autenticado' not in st.session_state:
    st.session_state.usuario_autenticado = False

# Header Compacto
col_title, col_turno = st.columns([2, 1])
with col_title:
    st.markdown("<h2 style='margin:0; color:#00205B;'>🚍 ARTEQ</h2>", unsafe_allow_html=True)
with col_turno:
    st.markdown(f"<p style='background:#00205B; color:white; padding:4px 8px; border-radius:4px; font-size:0.8rem; margin:0; text-align:center;'><b>{turno}</b></p>", unsafe_allow_html=True)

# --- FASE 1: ESCOLHA DA PORTA DE ENTRADA ---
if st.session_state.perfil_selecionado is None:
    st.markdown("<p style='font-size:0.9rem; margin:0.3rem 0;'>Selecione sua categoria:</p>", unsafe_allow_html=True)
    
    col1, col2, col3 = st.columns(3, gap="small")
    with col1:
        if st.button("🏢 MATRIZ", use_container_width=True):
            st.session_state.perfil_selecionado = "Matriz"
            st.rerun()
    with col2:
        if st.button("🚍 MOTORISTA", use_container_width=True):
            st.session_state.perfil_selecionado = "Motorista"
            st.rerun()
    with col3:
        if st.button("👷‍♂️ FUNC.", use_container_width=True):
            st.session_state.perfil_selecionado = "Funcionario"
            st.rerun()
    
    # Info Compacta
    with st.expander("ℹ️ Info ARTEQ", expanded=False):
        st.markdown("**📍 Okazaki, Aichi**  \n4 Chome-3-12 Hane Kitamachi, 444-0831", unsafe_allow_html=True)
        st.markdown("**📞** [0564-55-9371](tel:+81564559371)", unsafe_allow_html=True)
        st.markdown("⏰ Seg-Qui: 08:00-17:00 | Sex: 08:30-17:00", unsafe_allow_html=True)
        
        st.divider()
        
        st.markdown("**🌐 Acesse nossas redes:**", unsafe_allow_html=True)
        st.markdown("""
        🌍 [Site ARTEQ](https://arteq.jp)  
        📘 [Facebook](https://facebook.com/arteqlogistica)  
        📷 [Instagram](https://instagram.com/arteqlogistica)  
        🐦 [Twitter](https://twitter.com/arteqlogistica)  
        💼 [LinkedIn](https://linkedin.com/company/arteq-logistica)
        """, unsafe_allow_html=True)

# --- FASE 2: VALIDAÇÃO DE NOME / ID ---
elif not st.session_state.usuario_autenticado:
    perfil = st.session_state.perfil_selecionado
    st.markdown(f"<p style='font-size:0.9rem;'>👤 <b>{perfil}</b></p>", unsafe_allow_html=True)
    
    nome_input = st.text_input("Nome ou ID:", label_visibility="collapsed").strip()
    
    col_ent, col_vol = st.columns(2, gap="small")
    with col_ent:
        if st.button("Entrar", use_container_width=True):
            banco = carregar_usuarios()
            
            # 1. Se o usuário já existe
            if nome_input in banco:
                if banco[nome_input] == perfil:
                    st.session_state.usuario_autenticado = True
                    st.session_state.nome_usuario = nome_input
                    st.rerun()
                else:
                    st.error("❌ Perfil incorreto!")
            
            # 2. Se for o primeiro acesso (Cadastro Automático)
            elif nome_input != "":
                salvar_usuario(nome_input, perfil)
                st.success("✅ Cadastrado!")
                st.session_state.usuario_autenticado = True
                st.session_state.nome_usuario = nome_input
                st.rerun()
    
    with col_vol:
        if st.button("⬅️ Voltar", use_container_width=True):
            st.session_state.perfil_selecionado = None
            st.rerun()

# --- FASE 3: ÁREAS RESTRITAS ---
else:
    perfil = st.session_state.perfil_selecionado
    nome = st.session_state.nome_usuario
    
    st.markdown(f"<p style='font-size:0.85rem; margin:0;'>👤 <b>{nome}</b> • {perfil}</p>", unsafe_allow_html=True)
    
    if perfil == "Matriz":
        st.markdown("<p style='font-size:0.9rem;'><b>📊 Painel de Controle - ARTEQ</b></p>", unsafe_allow_html=True)
        
        # Inicializar estado de auto-refresh
        if 'auto_refresh_matriz' not in st.session_state:
            st.session_state.auto_refresh_matriz = True
        
        # Checkbox para auto-refresh
        col_titulo, col_refresh = st.columns([2, 1], gap="small")
        with col_titulo:
            st.markdown("<p style='font-size:0.85rem; margin:0;'>🚍 Status dos Ônibus</p>", unsafe_allow_html=True)
        with col_refresh:
            st.session_state.auto_refresh_matriz = st.checkbox("Auto", value=True, label_visibility="collapsed")
        
        # Obter estatísticas por ônibus
        stats_onibus = contar_por_onibus()
        
        # Exibir cada ônibus em cards
        st.markdown("<p style='font-size:0.8rem; margin:0.3rem 0;'><b>Confirmações em Tempo Real</b></p>", unsafe_allow_html=True)
        
        cols = st.columns(2, gap="small")
        for idx, num_onibus in enumerate([1, 2, 3, 4]):
            col = cols[idx % 2]
            with col:
                stats = stats_onibus[num_onibus]
                total = stats["vou"] + stats["nao_vou"]
                percentual = int((stats["vou"] / 12) * 100) if total > 0 else 0
                
                # Card clicável com expander
                with st.expander(f"🚍 Ônibus {num_onibus} - ✅ {stats['vou']}/12 | ❌ {stats['nao_vou']}", expanded=False):
                    # Barra de progresso
                    st.markdown(f"""
                    <div style='background: linear-gradient(135deg, #667eea 0%, #764ba2 100%); 
                                border-radius: 8px; 
                                padding: 10px; 
                                color: white;
                                text-align: center;
                                margin-bottom: 8px;'>
                        <p style='font-size: 0.9rem; margin: 2px 0;'>{percentual}% preenchido</p>
                        <div style='background: rgba(255,255,255,0.3); 
                                   border-radius: 4px; 
                                   height: 6px; 
                                   margin: 4px 0;
                                   overflow: hidden;'>
                            <div style='background: #4CAF50; 
                                      height: 100%; 
                                      width: {percentual}%;
                                      transition: width 0.3s;'></div>
                        </div>
                    </div>
                    """, unsafe_allow_html=True)
                    
                    # Obter listas de funcionários
                    funcionarios = obter_funcionarios_por_onibus(num_onibus)
                    
                    # Confirmados
                    if funcionarios["confirmados"]:
                        st.markdown("**✅ Confirmados:**")
                        for func in funcionarios["confirmados"]:
                            sobrenome = extrair_ultimo_sobrenome(func)
                            st.markdown(f"<p style='margin: 2px 0; font-size: 0.85rem;'>✓ {sobrenome} ({func})</p>", unsafe_allow_html=True)
                    
                    # Recusados
                    if funcionarios["recusados"]:
                        st.markdown("**❌ Recusados:**")
                        for func in funcionarios["recusados"]:
                            sobrenome = extrair_ultimo_sobrenome(func)
                            st.markdown(f"<p style='margin: 2px 0; font-size: 0.85rem;'>✗ {sobrenome} ({func})</p>", unsafe_allow_html=True)
                    
                    # Não confirmados
                    if funcionarios["nao_confirmados"]:
                        st.markdown("**⏳ Aguardando confirmação:**")
                        for func in funcionarios["nao_confirmados"]:
                            sobrenome = extrair_ultimo_sobrenome(func)
                            st.markdown(f"<p style='margin: 2px 0; font-size: 0.85rem;'>⊘ {sobrenome} ({func})</p>", unsafe_allow_html=True)
                    
                    if not funcionarios["confirmados"] and not funcionarios["recusados"] and not funcionarios["nao_confirmados"]:
                        st.caption("Nenhum funcionário registrado")
        
        st.divider()
        
        # Resumo geral
        total_geral = sum(stats["vou"] + stats["nao_vou"] for stats in stats_onibus.values())
        total_vou = sum(stats["vou"] for stats in stats_onibus.values())
        total_nao_vou = sum(stats["nao_vou"] for stats in stats_onibus.values())
        
        col1, col2, col3 = st.columns(3, gap="small")
        with col1:
            st.metric("Total Confirmados", total_vou, delta=f"{int((total_vou / 48) * 100)}%")
        with col2:
            st.metric("Recusados", total_nao_vou)
        with col3:
            st.metric("Total", f"{total_geral}/48")
        
        # Auto-refresh automático a cada 2 segundos
        if st.session_state.auto_refresh_matriz:
            time.sleep(2)
            st.rerun()
        
        
    elif perfil == "Motorista":
        # Inicializar estado de auto-refresh
        if 'auto_refresh' not in st.session_state:
            st.session_state.auto_refresh = True
        
        # Cabeçalho compacto - ultra reduzido
        col_titulo, col_refresh = st.columns([2, 1], gap="small")
        with col_titulo:
            st.markdown("<p style='font-size:0.85rem; margin:0;'><b>🚍 Ônibus</b></p>", unsafe_allow_html=True)
        with col_refresh:
            st.session_state.auto_refresh = st.checkbox("Auto", value=True, label_visibility="collapsed")
        
        # Carregar confirmações
        confirmacoes = carregar_confirmacoes()
        
        # Contar presentes e ausentes
        presentes = [k for k, v in confirmacoes.items() if v["status"] == "VOU"]
        ausentes = [k for k, v in confirmacoes.items() if v["status"] == "NÃO VOU"]
        
        # Estatísticas em 1 linha - reduzidas
        st.markdown(f"<p style='font-size:0.75rem; margin:0.1rem 0;'>✅ {len(presentes)} | ❌ {len(ausentes)} | 📊 {len(presentes)}/12</p>", unsafe_allow_html=True)
        
        # Criar mapa de assentos
        mapa_assentos = {}
        for pessoa, dados in confirmacoes.items():
            if "assento" in dados:
                mapa_assentos[dados["assento"]] = {
                    "pessoa": pessoa,
                    "status": dados["status"]
                }
        
        # CSS para estilização do ônibus em formato realista - COMPACTO
        st.markdown("""
        <style>
        .onibus-container {
            max-width: 150px;
            margin: 0 auto;
            background-color: #f5f5f5;
            border-radius: 8px;
            padding: 4px;
            border: 2px solid #333;
        }
        .onibus-linha {
            display: grid;
            grid-template-columns: 1fr 16px 1fr;
            gap: 1px;
            margin-bottom: 2px;
            align-items: center;
        }
        .assento-mini {
            width: 100%;
            aspect-ratio: 1;
            border-radius: 2px;
            display: flex;
            flex-direction: column;
            align-items: center;
            justify-content: center;
            font-weight: bold;
            border: 1px solid #ccc;
            min-height: 20px;
            overflow: hidden;
            font-size: 6px;
            flex-wrap: wrap;
        }
        .assento-vazio {
            background-color: #e0e0e0;
            color: #666;
            font-size: 8px;
        }
        .assento-ocupado {
            background-color: #4CAF50;
            color: white;
            border-color: #45a049;
        }
        .assento-recusado {
            background-color: #f44336;
            color: white;
            border-color: #da190b;
        }
        .assento-emoji {
            font-size: 10px;
            line-height: 1;
        }
        .assento-nome {
            font-size: 5px;
            font-weight: bold;
            text-align: center;
            width: 100%;
            word-break: break-word;
            color: inherit;
        }
        .corredor {
            text-align: center;
            font-weight: bold;
            color: #666;
            font-size: 6px;
        }
        </style>
        """, unsafe_allow_html=True)
        
        # Renderizar ônibus em formato realista (2 colunas - 12 assentos)
        html_onibus = '<div class="onibus-container">'
        
        for linha in range(1, 7):  # 6 linhas (12 assentos)
            assento_esq = (linha - 1) * 2 + 1
            assento_dir = assento_esq + 1
            
            html_onibus += '<div class="onibus-linha">'
            
            # Assento esquerdo
            if assento_esq in mapa_assentos:
                dados = mapa_assentos[assento_esq]
                sobrenome = extrair_ultimo_sobrenome(dados["pessoa"])
                if dados["status"] == "VOU":
                    html_onibus += f'<div class="assento-mini assento-ocupado" title="{dados["pessoa"]}"><div class="assento-emoji">✅</div><div class="assento-nome">{sobrenome}</div></div>'
                else:
                    html_onibus += f'<div class="assento-mini assento-recusado" title="{dados["pessoa"]}"><div class="assento-emoji">❌</div><div class="assento-nome">{sobrenome}</div></div>'
            else:
                html_onibus += f'<div class="assento-mini assento-vazio">{assento_esq}</div>'
            
            # Corredor
            html_onibus += '<div class="corredor">||</div>'
            
            # Assento direito
            if assento_dir in mapa_assentos:
                dados = mapa_assentos[assento_dir]
                sobrenome = extrair_ultimo_sobrenome(dados["pessoa"])
                if dados["status"] == "VOU":
                    html_onibus += f'<div class="assento-mini assento-ocupado" title="{dados["pessoa"]}"><div class="assento-emoji">✅</div><div class="assento-nome">{sobrenome}</div></div>'
                else:
                    html_onibus += f'<div class="assento-mini assento-recusado" title="{dados["pessoa"]}"><div class="assento-emoji">❌</div><div class="assento-nome">{sobrenome}</div></div>'
            else:
                html_onibus += f'<div class="assento-mini assento-vazio">{assento_dir}</div>'
            
            html_onibus += '</div>'
        
        html_onibus += '</div>'
        st.markdown(html_onibus, unsafe_allow_html=True)
        
        # Lista detalhada (colapsável)
        with st.expander("📋 Lista Detalhada"):
            if presentes or ausentes:
                col_info1, col_info2 = st.columns(2)
                
                with col_info1:
                    st.markdown("**✅ Confirmados:**")
                    if presentes:
                        for pessoa in presentes:
                            assento = confirmacoes[pessoa].get("assento", "?")
                            st.caption(f"🪑 {assento}: {pessoa}")
                    else:
                        st.caption("Nenhum confirmado")
                
                with col_info2:
                    st.markdown("**❌ Recusados:**")
                    if ausentes:
                        for pessoa in ausentes:
                            assento = confirmacoes[pessoa].get("assento", "?")
                            st.caption(f"❌ {assento}: {pessoa}")
                    else:
                        st.caption("Nenhum recusado")
            else:
                st.caption("Nenhuma confirmação registrada.")
        
        # Botão para limpar (bem compacto)
        col_limpar, col_espaco = st.columns([1, 3])
        with col_limpar:
            if st.button("🔄 Limpar", use_container_width=True):
                if os.path.exists('confirmacoes.json'):
                    os.remove('confirmacoes.json')
                st.success("Lista limpa!")
                st.rerun()
        
        # Auto-refresh automático a cada 2 segundos
        if st.session_state.auto_refresh:
            time.sleep(2)
            st.rerun()

    
    elif perfil == "Funcionario":
        st.markdown("<p style='font-size:0.9rem; margin:0;'><b>Confirme sua Presença</b></p>", unsafe_allow_html=True)
        
        # Verificar se usuário já confirmou
        confirmacoes = carregar_confirmacoes()
        status_atual = None
        assento_atual = None
        
        if nome in confirmacoes:
            status_atual = confirmacoes[nome]["status"]
            assento_atual = confirmacoes[nome].get("assento", "?")
        
        # Mostrar status atual - muito compacto
        if status_atual:
            if status_atual == "VOU":
                st.markdown(f"<p style='background:#4CAF50; color:white; padding:4px 8px; border-radius:4px; font-size:0.85rem; margin:0.2rem 0;'>✅ Confirmado • Assento {assento_atual}</p>", unsafe_allow_html=True)
            else:
                st.markdown(f"<p style='background:#f44336; color:white; padding:4px 8px; border-radius:4px; font-size:0.85rem; margin:0.2rem 0;'>❌ Recusado • Assento {assento_atual}</p>", unsafe_allow_html=True)
        
        # Botões compactos
        col_v, col_n = st.columns(2, gap="small")
        with col_v:
            if st.button("✅ VOU VIAJAR", use_container_width=True, key="btn_vou"):
                salvar_confirmacao(nome, "VOU")
                st.success("✅ Confirmado!")
                st.balloons()
                time.sleep(1)
                st.rerun()
        
        with col_n:
            if st.button("❌ NÃO VOU", use_container_width=True, key="btn_nao_vou"):
                salvar_confirmacao(nome, "NÃO VOU")
                st.error("❌ Recusado!")
                time.sleep(1)
                st.rerun()
    
    # Botão Sair fixo e compacto
    if st.button("Sair", use_container_width=True):
        st.session_state.usuario_autenticado = False
        st.session_state.perfil_selecionado = None
        st.rerun()
