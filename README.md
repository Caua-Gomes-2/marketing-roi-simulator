                    # 📊 Marketing ROI Simulator

Projeto de análise de dados focado em **avaliação de ROI e simulação de cenários de investimento em campanhas de marketing digital**, com foco em **tomada de decisão orientada a dados**.

---

## 🎯 Objetivo do Projeto

Avaliar o desempenho de canais de marketing a partir de métricas financeiras e simular cenários de redistribuição de orçamento para:

- Reduzir prejuízo
- Identificar canais mais eficientes
- Apoiar decisões estratégicas de investimento

---

## 🧠 Perguntas de Negócio Respondidas

- Quais canais apresentam pior e melhor ROI?
- Maior investimento garante melhor retorno?
- Como redistribuir orçamento para reduzir perdas?
- Qual o impacto de pausar ou priorizar determinados canais?

---

## 🛠️ Stack Utilizada

- Python
- Pandas
- NumPy
- Métricas de negócio (ROI, CAC, margem)
- Simulação de cenários
- Análise exploratória e visual

---

## 📁 Estrutura do Projeto

marketing-roi-project/
│
├── src/
│ ├── 01_preparacao_dados.py
│ ├── 02_calculo_metricas.py
│ └── 03_simulacao_cenarios.py
│
├── notebooks/
│ └── 01_eda_visual.ipynb
│
├── data/
│ ├── raw/ # dados brutos (não versionados)
│ └── processed/ # dados processados (não versionados)
│
├── requirements.txt
└── README.md

---

## 🔄 Pipeline de Análise

1. **Preparação dos dados**
   - Limpeza
   - Padronização
   - Validações

2. **Cálculo de métricas**
   - ROI
   - CAC
   - Margem
   - Agregações por canal

3. **Simulação de cenários**
   - Pausa de canais ineficientes
   - Redistribuição de orçamento
   - Comparação com baseline

---

## 📊 Principais Insights

- Todos os canais apresentaram ROI negativo no cenário base
- Afiliados foi o canal com pior desempenho
- TikTok Ads apresentou o melhor ROI relativo
- Redistribuição de orçamento reduziu o prejuízo em até ~20%
- Investimento isolado não garante eficiência

---

## ▶️ Como Executar o Projeto

```bash
pip install -r requirements.txt
python src/01_preparacao_dados.py
python src/02_calculo_metricas.py
python src/03_simulacao_cenarios.py
```

Observações


Os dados utilizados são sintéticos, com estrutura realista

Pastas data/raw e data/processed não são versionadas

O foco do projeto é raciocínio analítico e tomada de decisão}



👤 Autor

Cauã Gomes
Analista de Dados
Python | SQL | Análise de Negócios