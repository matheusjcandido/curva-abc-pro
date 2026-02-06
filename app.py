import streamlit as st
import pandas as pd
import numpy as np
import io
import base64
import re
from datetime import datetime
import plotly.express as px
import plotly.graph_objects as go
from plotly.subplots import make_subplots
import math

# Configuração da página
st.set_page_config(
    page_title="Curva ABC Online - Gerador Gratuito",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="collapsed",
    menu_items={
        'About': "Gerador de Curva ABC Online - Ferramenta gratuita para análise de Pareto em orçamentos de obras."
    }
)

# CSS Moderno
st.markdown("""
<style>
    /* Reset e Base */
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&display=swap');
    
    html, body, [class*="css"] {
        font-family: 'Inter', sans-serif;
    }
    
    /* Header Principal */
    .main-header {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        padding: 3rem 2rem;
        border-radius: 20px;
        margin-bottom: 2rem;
        text-align: center;
        color: white;
        box-shadow: 0 10px 40px rgba(102, 126, 234, 0.3);
    }
    
    .main-header h1 {
        font-size: 2.5rem;
        font-weight: 700;
        margin-bottom: 0.5rem;
        color: white !important;
    }
    
    .main-header p {
        font-size: 1.1rem;
        opacity: 0.95;
        max-width: 600px;
        margin: 0 auto;
    }
    
    /* Cards de Features */
    .feature-grid {
        display: grid;
        grid-template-columns: repeat(auto-fit, minmax(200px, 1fr));
        gap: 1rem;
        margin: 2rem 0;
    }
    
    .feature-card {
        background: white;
        padding: 1.5rem;
        border-radius: 12px;
        text-align: center;
        box-shadow: 0 2px 12px rgba(0,0,0,0.08);
        border: 1px solid #f0f0f0;
        transition: transform 0.2s, box-shadow 0.2s;
    }
    
    .feature-card:hover {
        transform: translateY(-2px);
        box-shadow: 0 4px 20px rgba(0,0,0,0.12);
    }
    
    .feature-icon {
        font-size: 2rem;
        margin-bottom: 0.5rem;
    }
    
    .feature-title {
        font-weight: 600;
        color: #1a1a2e;
        margin-bottom: 0.3rem;
    }
    
    .feature-desc {
        font-size: 0.85rem;
        color: #666;
    }
    
    /* Upload Area */
    .upload-section {
        background: #f8f9ff;
        border: 2px dashed #667eea;
        border-radius: 16px;
        padding: 2rem;
        text-align: center;
        margin: 2rem 0;
    }
    
    /* Métricas */
    .metric-card {
        background: white;
        padding: 1.5rem;
        border-radius: 12px;
        box-shadow: 0 2px 12px rgba(0,0,0,0.06);
        text-align: center;
        border-left: 4px solid #667eea;
    }
    
    .metric-value {
        font-size: 1.8rem;
        font-weight: 700;
        color: #1a1a2e;
    }
    
    .metric-label {
        font-size: 0.85rem;
        color: #666;
        text-transform: uppercase;
        letter-spacing: 0.5px;
    }
    
    /* Classe Tags */
    .classe-a { 
        background: linear-gradient(135deg, #11998e, #38ef7d);
        color: white;
        padding: 4px 12px;
        border-radius: 20px;
        font-weight: 600;
        font-size: 0.85rem;
    }
    .classe-b { 
        background: linear-gradient(135deg, #f093fb, #f5576c);
        color: white;
        padding: 4px 12px;
        border-radius: 20px;
        font-weight: 600;
        font-size: 0.85rem;
    }
    .classe-c { 
        background: linear-gradient(135deg, #4facfe, #00f2fe);
        color: white;
        padding: 4px 12px;
        border-radius: 20px;
        font-weight: 600;
        font-size: 0.85rem;
    }
    
    /* Botões */
    .stButton > button {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        color: white;
        border: none;
        padding: 0.75rem 2rem;
        border-radius: 10px;
        font-weight: 600;
        font-size: 1rem;
        transition: all 0.3s;
        box-shadow: 0 4px 15px rgba(102, 126, 234, 0.3);
    }
    
    .stButton > button:hover {
        transform: translateY(-2px);
        box-shadow: 0 6px 20px rgba(102, 126, 234, 0.4);
    }
    
    /* Expander */
    .streamlit-expanderHeader {
        background: #f8f9ff;
        border-radius: 10px;
        font-weight: 600;
    }
    
    /* Tabela */
    .dataframe {
        border-radius: 10px;
        overflow: hidden;
    }
    
    /* Footer */
    .footer {
        text-align: center;
        padding: 2rem;
        color: #888;
        font-size: 0.85rem;
        margin-top: 3rem;
        border-top: 1px solid #eee;
    }
    
    /* Como Funciona */
    .steps-container {
        display: flex;
        justify-content: center;
        gap: 1rem;
        flex-wrap: wrap;
        margin: 2rem 0;
    }
    
    .step-item {
        display: flex;
        align-items: center;
        gap: 0.5rem;
        background: white;
        padding: 0.75rem 1.25rem;
        border-radius: 30px;
        box-shadow: 0 2px 8px rgba(0,0,0,0.06);
    }
    
    .step-number {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        color: white;
        width: 28px;
        height: 28px;
        border-radius: 50%;
        display: flex;
        align-items: center;
        justify-content: center;
        font-weight: 700;
        font-size: 0.85rem;
    }
    
    /* Hide Streamlit branding */
    #MainMenu {visibility: hidden;}
    footer {visibility: hidden;}
    
    /* Responsivo */
    @media (max-width: 768px) {
        .main-header h1 {
            font-size: 1.8rem;
        }
        .main-header {
            padding: 2rem 1rem;
        }
    }
</style>
""", unsafe_allow_html=True)

# --- Funções Auxiliares ---

def detectar_delimitador(sample_content):
    delimiters = [';', ',', '\t', '|']
    counts = {d: sample_content.count(d) for d in delimiters}
    if counts.get(';', 0) > 0 and counts[';'] >= counts.get(',', 0) * 0.8: return ';'
    counts = {k: v for k, v in counts.items() if v > 0}
    if not counts: return ','
    return max(counts, key=counts.get)

def encontrar_linha_cabecalho(df_preview):
    cabecalhos_possiveis = [
        'CÓDIGO', 'ITEM', 'DESCRIÇÃO', 'CUSTO', 'VALOR', 'TOTAL', 'PREÇO', 'SERVIÇO',
        'UNID', 'UNIDADE', 'UM', 'QUANT', 'QTD', 'QUANTIDADE', 'UNITÁRIO', 'UNITARIO'
    ]
    max_matches = 0; header_row_index = 0
    for i in range(min(20, len(df_preview))):
        try:
            row_values = df_preview.iloc[i].dropna().astype(str).str.upper().tolist()
            current_matches = sum(any(keyword in cell for keyword in cabecalhos_possiveis) for cell in row_values)
            if 'DESCRIÇÃO' in row_values or 'CODIGO' in row_values or 'CÓDIGO' in row_values: current_matches += 2
            if current_matches > max_matches: max_matches = current_matches; header_row_index = i
        except Exception: continue
    if max_matches < 2 and df_preview.iloc[0].isnull().all():
         if len(df_preview) > 1 and not df_preview.iloc[1].isnull().all(): return 1
    elif max_matches == 0: return 0
    return header_row_index

def sanitizar_dataframe(df):
    if df is None: return None
    df_clean = df.copy(); new_columns = []; seen_columns = {}
    for i, col in enumerate(df_clean.columns):
        col_str = str(col).strip() if pd.notna(col) else f"coluna_{i}"
        if not col_str: col_str = f"coluna_{i}"
        col_base = col_str.rsplit('_', 1)[0] if '_' in col_str and col_str.rsplit('_', 1)[-1].isdigit() else col_str
        count = seen_columns.get(col_base, 0)
        while col_str in seen_columns: count += 1; col_str = f"{col_base}_{count}"
        seen_columns[col_str] = 0; new_columns.append(col_str)
    df_clean.columns = new_columns
    for col in df_clean.columns:
        try:
            if pd.api.types.is_numeric_dtype(df_clean[col].dtype): continue
            converted_col = pd.to_numeric(df_clean[col], errors='coerce')
            if not converted_col.isnull().all() and converted_col.notnull().sum() / len(df_clean[col]) > 0.5: df_clean[col] = converted_col; continue
            if df_clean[col].dtype == 'object':
                 try:
                      converted_dt = pd.to_datetime(df_clean[col], errors='coerce')
                      if not converted_dt.isnull().all() and converted_dt.notnull().sum() / len(df_clean[col]) > 0.5: df_clean[col] = converted_dt; continue
                 except Exception: pass
            if df_clean[col].dtype == 'object' or df_clean[col].apply(type).nunique() > 1: df_clean[col] = df_clean[col].astype(str).replace('nan', '', regex=False).replace('NaT', '', regex=False)
            if isinstance(df_clean[col].dtype, pd.StringDtype) or df_clean[col].dtype == 'object':
                 if df_clean[col].apply(lambda x: isinstance(x, str)).any(): df_clean[col] = df_clean[col].astype(str).str.replace('\x00', '', regex=False)
        except Exception:
            try: df_clean[col] = df_clean[col].astype(str)
            except Exception: pass
    df_clean = df_clean.dropna(how='all').dropna(axis=1, how='all')
    return df_clean

def analyze_excel_sheets(file_content):
    try:
        excel_file = pd.ExcelFile(io.BytesIO(file_content))
        sheet_names = excel_file.sheet_names
        target_sheet_name = None
        target_variations = ['planilhasintetica', 'planilhasintética', 'sintetica', 'sintética', 'planilha_sintética']
        for sheet in sheet_names:
            normalized_name = re.sub(r'[\s_]', '', sheet).lower()
            if normalized_name in target_variations:
                target_sheet_name = sheet
                break
        return sheet_names, target_sheet_name
    except Exception as e:
        st.error(f"Erro ao analisar abas do Excel: {e}")
        return None, None

def load_and_process_sheet(file_content, sheet_to_read, is_excel, file_name=None):
    df = None; linha_cabecalho = 0
    try:
        if is_excel:
            engine_to_use = 'openpyxl' if file_name and file_name.endswith('.xlsx') else 'xlrd'
            try:
                df_preview = pd.read_excel(io.BytesIO(file_content), sheet_name=sheet_to_read, nrows=25, header=None, engine=engine_to_use)
                linha_cabecalho = encontrar_linha_cabecalho(df_preview)
            except Exception: linha_cabecalho = 0
            df = pd.read_excel(io.BytesIO(file_content), sheet_name=sheet_to_read, header=linha_cabecalho, engine=engine_to_use)
        else:
            decoded_content = None; encodings_to_try = ['utf-8', 'latin1', 'cp1252']
            for enc in encodings_to_try:
                try: decoded_content = file_content.decode(enc); break
                except UnicodeDecodeError: continue
            if decoded_content is None: st.error("Erro decodificação CSV."); return None
            if not decoded_content.strip(): st.error("Arquivo CSV vazio."); return None
            delimitador = detectar_delimitador(decoded_content[:5000])
            try: df_preview = pd.read_csv(io.StringIO(decoded_content), delimiter=delimitador, nrows=25, header=None, skipinitialspace=True, low_memory=False); linha_cabecalho = encontrar_linha_cabecalho(df_preview)
            except Exception: linha_cabecalho = 0
            df = pd.read_csv(io.StringIO(decoded_content), delimiter=delimitador, header=linha_cabecalho, on_bad_lines='warn', skipinitialspace=True, low_memory=False)
        if df is not None:
            df = df.dropna(how='all').dropna(axis=1, how='all')
            if df.empty: st.error("Arquivo/Aba vazio(a) após limpeza."); return None
            df = sanitizar_dataframe(df)
            if df is None or df.empty: st.error("Falha sanitização."); return None
            return df
        else: return None
    except Exception as e: st.error(f"Erro ao carregar dados: {e}"); return None

def limpar_valor(valor):
    if pd.isna(valor): return 0.0
    if isinstance(valor, (int, float, np.number)): return float(valor)
    s = str(valor).strip(); s = re.sub(r'[R$€£¥\s]', '', s)
    if ',' in s and '.' in s: s = s.replace('.', '', s.count('.') - 1).replace(',', '.') if s.rfind(',') > s.rfind('.') else s.replace(',', '')
    elif ',' in s: s = s.replace(',', '.')
    s = re.sub(r'[^\d.]', '', s)
    try: return float(s) if s else 0.0
    except ValueError: return 0.0

def limpar_quantidade(qtd):
    if pd.isna(qtd): return 0.0
    if isinstance(qtd, (int, float, np.number)): return float(qtd)
    s = str(qtd).strip()
    if not s: return 0.0
    s = re.sub(r'[\s]', '', s)
    if ',' in s and '.' in s: s = s.replace('.', '', s.count('.') - 1).replace(',', '.') if s.rfind(',') > s.rfind('.') else s.replace(',', '')
    elif ',' in s: s = s.replace(',', '.')
    s = re.sub(r'[^\d.]', '', s)
    try: return float(s) if s else 0.0
    except ValueError: return 0.0

def truncate(number, decimals=0):
    if not isinstance(number, (int, float, np.number)): return number
    if math.isnan(number) or math.isinf(number): return number
    factor = 10.0 ** decimals
    return math.trunc(number * factor) / factor

def identificar_colunas(df):
    identified_cols = {}
    cols_lower_map = {str(col).lower().strip(): col for col in df.columns}
    df_cols_list = list(df.columns)

    exact_matches = {
        'codigo': ['código do serviço', 'código', 'codigo', 'cod.', 'item', 'ref'],
        'descricao': ['descrição do serviço', 'descrição', 'descricao', 'desc', 'especificação', 'serviço'],
        'valor': ['custo total', 'valor total', 'preço total', 'total', 'valor'],
        'unidade': ['unidade de medida', 'unid', 'unidade', 'und', 'um'],
        'quantidade': ['quantidade', 'quantidade total', 'quant', 'qtd', 'qtde'],
        'custo_unitario': ['custo unitário', 'preço unitário', 'valor unitário', 'custo unitario', 'preco unitario', 'valor unitario', 'unitário']
    }

    for target, patterns in exact_matches.items():
        if target in identified_cols:
            continue
        for pattern in patterns:
            if pattern in cols_lower_map:
                col_original = cols_lower_map[pattern]
                if col_original not in identified_cols.values():
                    is_num_ok = True
                    if target in ['valor', 'custo_unitario', 'quantidade']:
                        is_num_ok = False
                        try:
                            is_num_ok = pd.api.types.is_numeric_dtype(df[col_original]) or \
                                        df[col_original].dropna().astype(str).str.contains(r'[\d,.]').any()
                        except Exception:
                            pass
                    if is_num_ok:
                        identified_cols[target] = col_original
                        break

    if 'quantidade' not in identified_cols and 'unidade' in identified_cols:
        col_unidade_nome = identified_cols['unidade']
        try:
            unidade_idx = df_cols_list.index(col_unidade_nome)
            if unidade_idx + 1 < len(df_cols_list):
                col_seguinte = df_cols_list[unidade_idx + 1]
                if col_seguinte not in identified_cols.values():
                    is_num_ok = False
                    try:
                        is_num_ok = pd.api.types.is_numeric_dtype(df[col_seguinte]) or \
                                    df[col_seguinte].dropna().astype(str).str.contains(r'[\d,.]').any()
                    except Exception:
                        pass
                    if is_num_ok:
                        identified_cols['quantidade'] = col_seguinte
        except ValueError:
            pass

    available = [c for c in df.columns if c not in identified_cols.values()]
    if 'descricao' not in identified_cols and available:
        try:
            mean_lengths = {col: df[col].astype(str).str.len().mean() for col in available}
            if mean_lengths:
                identified_cols['descricao'] = max(mean_lengths, key=mean_lengths.get)
        except Exception:
            pass

    available = [c for c in df.columns if c not in identified_cols.values()]
    if 'valor' not in identified_cols and available:
        col_sums = {}
        for col in available:
            try:
                vals = df[col].apply(limpar_valor)
                s = vals.sum()
                c = vals.count()
                l = len(df)
                if c > l * 0.1:
                    col_sums[col] = s
            except Exception:
                continue
        if col_sums:
            best_val_col = max(col_sums, key=col_sums.get)
            if col_sums[best_val_col] > 0:
                identified_cols['valor'] = best_val_col

    return (identified_cols.get('codigo'), identified_cols.get('descricao'), identified_cols.get('valor'),
            identified_cols.get('unidade'), identified_cols.get('quantidade'), identified_cols.get('custo_unitario'))


def gerar_curva_abc(df, col_cod, col_desc, col_val, col_un=None, col_qtd=None, col_cu=None, lim_a=80, lim_b=95):
    essential = {'Código': col_cod, 'Descrição': col_desc, 'Valor': col_val}
    if not all(essential.values()) or not all(c in df.columns for c in essential.values()): 
        st.error("Colunas essenciais inválidas.")
        return None, 0, None
    optional = {'unidade': col_un, 'quantidade': col_qtd, 'custo_unitario': col_cu}
    cols_to_use = list(essential.values()) + [c for c in optional.values() if c and c in df.columns]
    valid_optional = {k: v for k, v in optional.items() if v and v in df.columns}

    try:
        df_work = df[list(set(cols_to_use))].copy()
        df_work['valor_original_num'] = df_work[col_val].apply(limpar_valor)
        df_work['codigo_str'] = df_work[col_cod].astype(str).str.strip()
        df_work['descricao_str'] = df_work[col_desc].astype(str).str.strip()
        if 'unidade' in valid_optional: df_work['unidade_str'] = df_work[valid_optional['unidade']].astype(str).str.strip()
        if 'quantidade' in valid_optional: df_work['quantidade_num'] = df_work[valid_optional['quantidade']].apply(limpar_quantidade)
        if 'custo_unitario' in valid_optional: df_work['custo_unitario_num'] = df_work[valid_optional['custo_unitario']].apply(limpar_valor)

        df_work = df_work[(df_work['valor_original_num'] > 0) & (df_work['codigo_str'] != '')]
        if df_work.empty: st.error("Nenhum item válido encontrado (valor original > 0)."); return None, 0, None

        agg_config = {'descricao': ('descricao_str', 'first'), 'valor_original_sum': ('valor_original_num', 'sum')}
        if 'unidade' in valid_optional: agg_config['unidade'] = ('unidade_str', 'first')
        if 'quantidade' in valid_optional: agg_config['quantidade'] = ('quantidade_num', 'sum')
        if 'custo_unitario' in valid_optional: agg_config['custo_unitario'] = ('custo_unitario_num', 'first')

        df_agg = df_work.groupby('codigo_str').agg(**agg_config).reset_index().rename(columns={'codigo_str': 'codigo'})

        def get_final_value(row):
            unit = str(row.get('unidade', '')).strip() if 'unidade' in df_agg.columns else ''
            valor_orig = row.get('valor_original_sum', 0.0)
            qtd = row.get('quantidade', 0)
            cu = row.get('custo_unitario', 0)
            qtd_is_valid = isinstance(qtd, (int, float, np.number)) and pd.notna(qtd)
            cu_is_valid = isinstance(cu, (int, float, np.number)) and pd.notna(cu)
            qtd = float(qtd) if qtd_is_valid else 0.0
            cu = float(cu) if cu_is_valid else 0.0
            if unit == '%':
                if cu_is_valid and cu >= 3000: return cu
                elif cu_is_valid and qtd_is_valid: return truncate(qtd * cu, 2)
                else: return 0.0
            else:
                if qtd_is_valid and cu_is_valid: return truncate(qtd * cu, 2)
                else: return valor_orig
        df_agg['valor'] = df_agg.apply(get_final_value, axis=1)

        df_agg = df_agg[df_agg['valor'] > 0]
        if df_agg.empty: st.error("Nenhum item com valor final > 0."); return None, 0, None
        if 'valor_original_sum' in df_agg.columns: df_agg = df_agg.drop(columns=['valor_original_sum'])

        v_total = df_agg['valor'].sum()
        if v_total <= 0: st.error("Valor total final é zero ou negativo."); return None, 0, None

        df_curve = df_agg.sort_values('valor', ascending=False).reset_index(drop=True)
        df_curve['percentual'] = (df_curve['valor'] / v_total * 100)
        df_curve['percentual_acumulado'] = df_curve['percentual'].cumsum()
        df_curve['custo_total_acumulado'] = df_curve['valor'].cumsum()
        df_curve['classificacao'] = df_curve['percentual_acumulado'].apply(lambda p: 'A' if p <= lim_a + 1e-9 else ('B' if p <= lim_b + 1e-9 else 'C'))
        df_curve['posicao'] = range(1, len(df_curve) + 1)

        final_cols_internal = ['codigo', 'descricao']
        if 'unidade' in df_curve.columns: final_cols_internal.append('unidade')
        if 'quantidade' in df_curve.columns: final_cols_internal.append('quantidade')
        if 'custo_unitario' in df_curve.columns: final_cols_internal.append('custo_unitario')
        final_cols_internal.extend(['valor', 'custo_total_acumulado', 'percentual', 'percentual_acumulado', 'classificacao'])
        df_final = df_curve.reindex(columns=final_cols_internal)
        df_curve_with_pos = df_curve

        return df_final, v_total, df_curve_with_pos
    except Exception as e: 
        st.error(f"Erro inesperado gerar curva: {str(e)}")
        return None, 0, None


def criar_graficos_plotly(df_curva_with_pos, valor_total, limite_a, limite_b):
    if df_curva_with_pos is None or df_curva_with_pos.empty: return None
    try:
        df_curva = df_curva_with_pos
        fig = make_subplots(
            rows=2, cols=2, 
            subplot_titles=("📈 Diagrama de Pareto", "💰 Distribuição por Valor", "📦 Distribuição por Quantidade", "🏆 Top 10 Itens"), 
            specs=[[{"secondary_y": True}, {"type": "pie"}], [{"type": "pie"}, {"type": "bar"}]], 
            vertical_spacing=0.15, 
            horizontal_spacing=0.1
        )
        
        colors = {'A': '#10b981', 'B': '#f59e0b', 'C': '#ef4444'}
        
        fig.add_trace(go.Bar(
            x=df_curva['posicao'], 
            y=df_curva['valor'], 
            name='Valor', 
            marker_color=df_curva['classificacao'].map(colors), 
            text=df_curva['codigo'], 
            hoverinfo='x+y+text+name'
        ), secondary_y=False, row=1, col=1)
        
        fig.add_trace(go.Scatter(
            x=df_curva['posicao'], 
            y=df_curva['percentual_acumulado'], 
            name='% Acumulado', 
            mode='lines+markers', 
            line=dict(color='#6366f1', width=3), 
            marker=dict(size=4)
        ), secondary_y=True, row=1, col=1)
        
        fig.add_hline(y=limite_a, line_dash="dash", line_color="#10b981", annotation_text=f"A ({limite_a}%)", secondary_y=True, row=1, col=1)
        fig.add_hline(y=limite_b, line_dash="dash", line_color="#f59e0b", annotation_text=f"B ({limite_b}%)", secondary_y=True, row=1, col=1)
        
        valor_classe = df_curva.groupby('classificacao')['valor'].sum().reindex(['A', 'B', 'C']).fillna(0)
        fig.add_trace(go.Pie(
            labels=valor_classe.index, 
            values=valor_classe.values, 
            name='Valor', 
            marker_colors=[colors.get(c, '#888') for c in valor_classe.index], 
            hole=0.5, 
            textinfo='percent+label'
        ), row=1, col=2)
        
        qtd_classe = df_curva['classificacao'].value_counts().reindex(['A', 'B', 'C']).fillna(0)
        fig.add_trace(go.Pie(
            labels=qtd_classe.index, 
            values=qtd_classe.values, 
            name='Quantidade', 
            marker_colors=[colors.get(c, '#888') for c in qtd_classe.index], 
            hole=0.5, 
            textinfo='percent+label'
        ), row=2, col=1)
        
        top10 = df_curva.head(10).sort_values('valor', ascending=True)
        fig.add_trace(go.Bar(
            y=top10['codigo'] + ' - ' + top10['descricao'].str[:25] + '...', 
            x=top10['valor'], 
            name='Top 10', 
            orientation='h', 
            marker_color=[colors.get(c, '#888') for c in top10['classificacao']], 
            text=top10['valor'].map('R$ {:,.0f}'.format), 
            textposition='outside'
        ), row=2, col=2)
        
        fig.update_layout(
            height=800, 
            showlegend=False, 
            paper_bgcolor='rgba(0,0,0,0)', 
            plot_bgcolor='rgba(0,0,0,0)',
            font=dict(family="Inter, sans-serif")
        )
        fig.update_yaxes(title_text="Valor (R$)", secondary_y=False, row=1, col=1, gridcolor='#f0f0f0')
        fig.update_yaxes(title_text="% Acumulado", secondary_y=True, row=1, col=1, range=[0, 101])
        fig.update_xaxes(title_text="Posição", row=1, col=1, gridcolor='#f0f0f0')
        fig.update_xaxes(title_text="Valor (R$)", row=2, col=2)
        fig.update_yaxes(tickfont_size=10, row=2, col=2)
        
        return fig
    except Exception as e: 
        st.error(f"Erro gráficos: {e}")
        return None


def get_download_link(df_orig, filename, text, file_format='csv'):
    try:
        df_download = df_orig.copy()
        rename_map = {
            'codigo': 'CÓDIGO', 'descricao': 'DESCRIÇÃO', 'unidade': 'UN', 
            'quantidade': 'QTD', 'custo_unitario': 'CUSTO UN.', 'valor': 'CUSTO TOTAL', 
            'custo_total_acumulado': 'ACUMULADO', 'percentual': '%', 
            'percentual_acumulado': '% ACUM.', 'classificacao': 'CLASSE'
        }
        df_download.rename(columns=rename_map, inplace=True)
        
        if file_format == 'csv':
            data = df_download.to_csv(index=False, sep=';', decimal=',', encoding='utf-8-sig')
            mime = 'text/csv'
        else:
            output = io.BytesIO()
            with pd.ExcelWriter(output, engine='xlsxwriter') as writer:
                df_download.to_excel(writer, sheet_name='Curva ABC', index=False)
                workbook = writer.book
                worksheet = writer.sheets['Curva ABC']
                header_fmt = workbook.add_format({'bold': True, 'bg_color': '#667eea', 'color': 'white', 'align': 'center'})
                for col_num, value in enumerate(df_download.columns.values):
                    worksheet.write(0, col_num, value, header_fmt)
                    worksheet.set_column(col_num, col_num, 15)
            output.seek(0)
            data = output.read()
            mime = 'application/vnd.openxmlformats-officedocument.spreadsheetml.sheet'
        
        st.download_button(label=text, data=data, file_name=filename, mime=mime, key=f"dl_{file_format}_{filename}")
    except Exception as e:
        st.error(f"Erro download: {e}")


def gerar_dados_exemplo():
    """Gera dados de exemplo para demonstração"""
    dados = {
        'codigo': ['01.01', '01.02', '02.01', '02.02', '03.01', '03.02', '04.01', '04.02', '05.01', '05.02', 
                   '06.01', '06.02', '07.01', '07.02', '08.01', '08.02', '09.01', '09.02', '10.01', '10.02'],
        'descricao': [
            'Estrutura metálica cobertura', 'Fundação radier', 'Alvenaria estrutural', 
            'Revestimento cerâmico', 'Instalações elétricas', 'Instalações hidráulicas',
            'Pintura látex PVA', 'Forro gesso', 'Esquadrias alumínio', 'Vidros temperados',
            'Piso vinílico', 'Impermeabilização', 'Paisagismo', 'Calçadas externas',
            'Ar condicionado', 'Louças e metais', 'Iluminação LED', 'Automação predial',
            'Limpeza final', 'Documentação as-built'
        ],
        'unidade': ['kg', 'm³', 'm²', 'm²', 'vb', 'vb', 'm²', 'm²', 'm²', 'm²',
                    'm²', 'm²', 'm²', 'm²', 'un', 'vb', 'un', 'vb', 'vb', 'vb'],
        'quantidade': [15000, 250, 1800, 1200, 1, 1, 2500, 1800, 350, 280,
                       1500, 450, 800, 600, 45, 1, 180, 1, 1, 1],
        'custo_unitario': [18.50, 580.00, 95.00, 85.00, 185000, 78000, 22.00, 45.00, 420.00, 180.00,
                           75.00, 95.00, 35.00, 65.00, 3200.00, 45000, 120.00, 85000, 15000, 8000],
        'valor': [277500, 145000, 171000, 102000, 185000, 78000, 55000, 81000, 147000, 50400,
                  112500, 42750, 28000, 39000, 144000, 45000, 21600, 85000, 15000, 8000]
    }
    return pd.DataFrame(dados)


# ============================================
# INTERFACE PRINCIPAL
# ============================================

# Header
st.markdown("""
<div class="main-header">
    <h1>📊 Curva ABC Online</h1>
    <p>Gere análises de Pareto para orçamentos de obras em segundos. 
    Gratuito, sem cadastro, direto no navegador.</p>
</div>
""", unsafe_allow_html=True)

# Features
st.markdown("""
<div class="feature-grid">
    <div class="feature-card">
        <div class="feature-icon">⚡</div>
        <div class="feature-title">Instantâneo</div>
        <div class="feature-desc">Resultados em segundos</div>
    </div>
    <div class="feature-card">
        <div class="feature-icon">🎯</div>
        <div class="feature-title">Inteligente</div>
        <div class="feature-desc">Detecta colunas automaticamente</div>
    </div>
    <div class="feature-card">
        <div class="feature-icon">📱</div>
        <div class="feature-title">Responsivo</div>
        <div class="feature-desc">Funciona no celular</div>
    </div>
    <div class="feature-card">
        <div class="feature-icon">🔒</div>
        <div class="feature-title">Seguro</div>
        <div class="feature-desc">Seus dados não saem do navegador</div>
    </div>
</div>
""", unsafe_allow_html=True)

# Como funciona
st.markdown("""
<div class="steps-container">
    <div class="step-item">
        <div class="step-number">1</div>
        <span>Faça upload da planilha</span>
    </div>
    <div class="step-item">
        <div class="step-number">2</div>
        <span>Confirme as colunas</span>
    </div>
    <div class="step-item">
        <div class="step-number">3</div>
        <span>Baixe a curva ABC</span>
    </div>
</div>
""", unsafe_allow_html=True)

# Tabs principais
tab1, tab2 = st.tabs(["📂 Minha Planilha", "🎮 Demonstração"])

with tab2:
    st.markdown("### 🎮 Veja como funciona")
    st.info("Clique no botão abaixo para gerar uma curva ABC com dados de exemplo.")
    
    if st.button("🚀 Gerar Exemplo", key="demo_btn"):
        df_demo = gerar_dados_exemplo()
        resultado, valor_total, df_curve = gerar_curva_abc(
            df_demo, 'codigo', 'descricao', 'valor', 'unidade', 'quantidade', 'custo_unitario', 50, 80
        )
        
        if resultado is not None:
            st.success("✅ Curva ABC gerada com sucesso!")
            
            # Métricas
            col1, col2, col3, col4 = st.columns(4)
            classes_count = resultado['classificacao'].value_counts().to_dict()
            
            with col1:
                st.metric("Total Itens", f"{len(resultado)}")
            with col2:
                st.metric("Valor Total", f"R$ {valor_total:,.0f}")
            with col3:
                st.metric("Itens Classe A", f"{classes_count.get('A', 0)}")
            with col4:
                perc_a = resultado[resultado['classificacao']=='A']['valor'].sum() / valor_total * 100
                st.metric("Valor Classe A", f"{perc_a:.0f}%")
            
            # Gráficos
            fig = criar_graficos_plotly(df_curve, valor_total, 50, 80)
            if fig:
                st.plotly_chart(fig, use_container_width=True)
            
            # Tabela
            st.dataframe(resultado, use_container_width=True, height=400)

with tab1:
    # Sidebar para configurações (dentro da tab)
    with st.expander("⚙️ Configurações dos Limites", expanded=False):
        col_a, col_b = st.columns(2)
        with col_a:
            lim_a = st.slider("Limite Classe A (%)", 30, 90, 50, 5, help="Itens até este percentual acumulado são Classe A")
        with col_b:
            lim_b = st.slider("Limite Classe B (%)", lim_a + 5, 98, 80, 5, help="Itens até este percentual acumulado são Classe B")
    
    # Upload
    st.markdown('<div class="upload-section">', unsafe_allow_html=True)
    uploaded_file = st.file_uploader(
        "📂 Arraste sua planilha aqui ou clique para selecionar",
        type=["csv", "xlsx", "xls"],
        help="Formatos aceitos: Excel (.xlsx, .xls) ou CSV"
    )
    st.markdown('</div>', unsafe_allow_html=True)
    
    # Estado da sessão
    if 'df_processed' not in st.session_state:
        st.session_state.df_processed = None
    if 'last_file' not in st.session_state:
        st.session_state.last_file = None
    
    if uploaded_file:
        # Reset se arquivo mudou
        if st.session_state.last_file != uploaded_file.name:
            st.session_state.df_processed = None
            st.session_state.last_file = uploaded_file.name
        
        file_bytes = uploaded_file.getvalue()
        is_excel = uploaded_file.name.lower().endswith(('.xlsx', '.xls'))
        
        # Análise de abas para Excel
        if is_excel and st.session_state.df_processed is None:
            sheet_names, target_sheet = analyze_excel_sheets(file_bytes)
            if sheet_names:
                if len(sheet_names) > 1:
                    selected_sheet = st.selectbox(
                        "📑 Selecione a aba:",
                        sheet_names,
                        index=sheet_names.index(target_sheet) if target_sheet else 0
                    )
                else:
                    selected_sheet = sheet_names[0]
            else:
                selected_sheet = 0
        else:
            selected_sheet = None
        
        # Carregar dados
        if st.session_state.df_processed is None:
            with st.spinner("🔄 Processando arquivo..."):
                df = load_and_process_sheet(file_bytes, selected_sheet, is_excel, uploaded_file.name)
                if df is not None:
                    st.session_state.df_processed = df
                    # Identificar colunas
                    cols = identificar_colunas(df)
                    st.session_state.col_codigo = cols[0]
                    st.session_state.col_descricao = cols[1]
                    st.session_state.col_valor = cols[2]
                    st.session_state.col_unidade = cols[3]
                    st.session_state.col_quantidade = cols[4]
                    st.session_state.col_custo_unitario = cols[5]
        
        if st.session_state.df_processed is not None:
            df = st.session_state.df_processed
            
            st.success(f"✅ Arquivo carregado: **{len(df)}** linhas encontradas")
            
            with st.expander("👀 Pré-visualização dos dados", expanded=False):
                st.dataframe(df.head(10), use_container_width=True)
            
            st.markdown("### 🎯 Confirme as Colunas")
            st.caption("O sistema detectou automaticamente. Ajuste se necessário.")
            
            cols = [''] + list(df.columns)
            def get_idx(val):
                return cols.index(val) if val and val in cols else 0
            
            c1, c2, c3 = st.columns(3)
            with c1:
                sel_cod = st.selectbox("📌 Código *", cols, index=get_idx(st.session_state.col_codigo))
            with c2:
                sel_desc = st.selectbox("📝 Descrição *", cols, index=get_idx(st.session_state.col_descricao))
            with c3:
                sel_val = st.selectbox("💰 Valor Total *", cols, index=get_idx(st.session_state.col_valor))
            
            c4, c5, c6 = st.columns(3)
            with c4:
                sel_un = st.selectbox("📏 Unidade", cols, index=get_idx(st.session_state.col_unidade))
            with c5:
                sel_qtd = st.selectbox("🔢 Quantidade", cols, index=get_idx(st.session_state.col_quantidade))
            with c6:
                sel_cu = st.selectbox("💵 Custo Unitário", cols, index=get_idx(st.session_state.col_custo_unitario))
            
            cols_ok = sel_cod and sel_desc and sel_val
            
            if not cols_ok:
                st.warning("⚠️ Selecione as colunas obrigatórias (*)")
            
            st.markdown("---")
            
            if st.button("🚀 Gerar Curva ABC", disabled=not cols_ok, use_container_width=True):
                with st.spinner("⏳ Gerando curva ABC..."):
                    resultado, valor_total, df_curve = gerar_curva_abc(
                        df, sel_cod, sel_desc, sel_val, 
                        sel_un if sel_un else None, 
                        sel_qtd if sel_qtd else None, 
                        sel_cu if sel_cu else None, 
                        lim_a, lim_b
                    )
                
                if resultado is not None:
                    st.balloons()
                    st.success("✅ Curva ABC gerada com sucesso!")
                    
                    # Métricas
                    st.markdown("### 📊 Resumo")
                    col1, col2, col3, col4 = st.columns(4)
                    classes_count = resultado['classificacao'].value_counts().to_dict()
                    val_classe = resultado.groupby('classificacao')['valor'].sum().to_dict()
                    
                    with col1:
                        st.metric("Total Itens", f"{len(resultado):,}")
                    with col2:
                        st.metric("Valor Total", f"R$ {valor_total:,.2f}")
                    with col3:
                        count_a = classes_count.get('A', 0)
                        st.metric("Itens Classe A", f"{count_a} ({count_a/len(resultado)*100:.0f}%)")
                    with col4:
                        val_a = val_classe.get('A', 0)
                        st.metric("Valor Classe A", f"{val_a/valor_total*100:.0f}%")
                    
                    # Análise
                    st.markdown("### 💡 Análise")
                    st.markdown(f"""
                    <div style="background: linear-gradient(135deg, #667eea22, #764ba222); padding: 1.5rem; border-radius: 12px; margin: 1rem 0;">
                        <p style="margin: 0; font-size: 1rem;">
                            <strong>{classes_count.get('A', 0)} itens</strong> ({classes_count.get('A', 0)/len(resultado)*100:.0f}% do total) 
                            representam <strong>{val_classe.get('A', 0)/valor_total*100:.0f}%</strong> do valor da obra.
                            Foque nesses itens para maior impacto no controle de custos.
                        </p>
                    </div>
                    """, unsafe_allow_html=True)
                    
                    # Gráficos
                    st.markdown("### 📈 Gráficos")
                    fig = criar_graficos_plotly(df_curve, valor_total, lim_a, lim_b)
                    if fig:
                        st.plotly_chart(fig, use_container_width=True)
                    
                    # Tabela
                    st.markdown("### 📋 Tabela Detalhada")
                    
                    # Filtros
                    col_f1, col_f2 = st.columns([1, 2])
                    with col_f1:
                        filtro_classe = st.multiselect(
                            "Filtrar classe:",
                            ['A', 'B', 'C'],
                            default=['A', 'B', 'C']
                        )
                    with col_f2:
                        busca = st.text_input("🔍 Buscar:", placeholder="Digite código ou descrição...")
                    
                    df_exibir = resultado[resultado['classificacao'].isin(filtro_classe)]
                    if busca:
                        df_exibir = df_exibir[
                            df_exibir['codigo'].str.contains(busca, case=False, na=False) |
                            df_exibir['descricao'].str.contains(busca, case=False, na=False)
                        ]
                    
                    st.dataframe(df_exibir, use_container_width=True, height=400)
                    
                    # Downloads
                    st.markdown("### 📥 Downloads")
                    col_dl1, col_dl2 = st.columns(2)
                    ts = datetime.now().strftime("%Y%m%d_%H%M")
                    with col_dl1:
                        get_download_link(resultado, f"curva_abc_{ts}.csv", "📄 Baixar CSV", 'csv')
                    with col_dl2:
                        get_download_link(resultado, f"curva_abc_{ts}.xlsx", "📊 Baixar Excel", 'excel')

# Footer
st.markdown("""
<div class="footer">
    <p>Desenvolvido com ❤️ para engenheiros e orçamentistas</p>
    <p style="font-size: 0.75rem; margin-top: 0.5rem;">
        Curva ABC Online © 2026 — Ferramenta gratuita de análise de Pareto
    </p>
</div>
""", unsafe_allow_html=True)

# SEO - Meta tags (via query params hack)
st.markdown("""
<!--
Curva ABC Online - Gerador Gratuito
Ferramenta online gratuita para gerar Curva ABC (análise de Pareto) em orçamentos de obras.
Ideal para engenheiros, orçamentistas e gestores de projetos de construção civil.
Keywords: curva abc, análise de pareto, orçamento de obras, gestão de custos, construção civil, 
planilha sintética, classificação ABC, engenharia de custos
-->
""", unsafe_allow_html=True)
