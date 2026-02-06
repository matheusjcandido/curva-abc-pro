# 📊 Curva ABC Online

Ferramenta gratuita para gerar **Curva ABC** (análise de Pareto) em orçamentos de obras.

![Python](https://img.shields.io/badge/Python-3.9+-blue.svg)
![Streamlit](https://img.shields.io/badge/Streamlit-1.28+-red.svg)
![License](https://img.shields.io/badge/License-MIT-green.svg)

## ✨ Funcionalidades

- 📂 Upload de planilhas Excel (.xlsx, .xls) e CSV
- 🎯 Detecção automática de colunas
- 📈 Gráficos interativos com Plotly
- 📥 Download em CSV e Excel
- 📱 Interface responsiva (funciona no celular)
- 🔒 Processamento local (seus dados não saem do navegador)
- 🎮 Modo demonstração com dados de exemplo

## 🚀 Como usar

### Online (Streamlit Cloud)

Acesse: **[curva-abc.streamlit.app](https://curva-abc-pro.streamlit.app)** *(em breve)*

### Local

```bash
# Clone o repositório
git clone https://github.com/matheusjcandido/curva-abc-pro.git
cd curva-abc-pro

# Instale as dependências
pip install -r requirements.txt

# Execute
streamlit run app.py
```

## 📋 Formato esperado da planilha

A ferramenta aceita planilhas com as seguintes colunas (detectadas automaticamente):

| Coluna | Obrigatória | Exemplo |
|--------|-------------|---------|
| Código | ✅ | 01.01.001 |
| Descrição | ✅ | Estrutura metálica |
| Valor Total | ✅ | R$ 150.000,00 |
| Unidade | ❌ | kg, m², un |
| Quantidade | ❌ | 1.500 |
| Custo Unitário | ❌ | R$ 100,00 |

## 🎨 Screenshots

![Screenshot](screenshot.png) *(em breve)*

## 📖 O que é Curva ABC?

A **Curva ABC** (ou análise de Pareto) é uma técnica de gestão que classifica itens em três categorias:

- **Classe A**: ~20% dos itens que representam ~80% do valor
- **Classe B**: ~30% dos itens que representam ~15% do valor  
- **Classe C**: ~50% dos itens que representam ~5% do valor

Essa classificação permite focar esforços nos itens mais impactantes do orçamento.

## 🛠️ Tecnologias

- [Streamlit](https://streamlit.io/) - Framework web
- [Pandas](https://pandas.pydata.org/) - Manipulação de dados
- [Plotly](https://plotly.com/) - Gráficos interativos
- [OpenPyXL](https://openpyxl.readthedocs.io/) - Leitura de Excel

## 📝 Licença

MIT License - veja [LICENSE](LICENSE) para detalhes.

## 👤 Autor

Desenvolvido por **Matheus Candido**

---

⭐ Se esta ferramenta foi útil, considere dar uma estrela no repositório!
