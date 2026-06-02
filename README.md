# Detecção de Fraudes em Cartão de Crédito

Análise exploratória de **1,3 milhão de transações** de cartão de crédito para identificar onde a fraude se concentra. O foco é responder, com dados, perguntas que o time anti-fraude faz: *quais categorias de comércio têm maior taxa de fraude? que valores típicos a fraude movimenta? a base é desbalanceada o suficiente pra exigir cuidado especial na modelagem?*

---

## Objetivo

Em fraude financeira, **o problema NUNCA é "achar 99% de transações normais"** — qualquer modelo que chuta "tudo normal" acerta 99%+ porque a base é absurdamente desbalanceada. O ponto é entender **onde** a fraude se esconde para que o monitoramento possa ser mais agudo nesses lugares.

Esta análise descritiva é o primeiro passo: antes de qualquer modelo, **mapear a distribuição real do problema**.

---

## Dataset

- **Fonte:** [Credit Card Transactions Fraud Detection Dataset (Kaggle)](https://www.kaggle.com/datasets/kartik2112/fraud-detection)
- **Arquivo usado:** `fraudTrain.csv`
- **Tamanho:** ~1,3 milhão de linhas
- **Colunas usadas:** `category` (tipo de comércio), `amt` (valor), `is_fraud` (0/1)

> O CSV não está versionado no repo por causa do tamanho — baixe direto do Kaggle e coloque na raiz.

---

## Stack

| Camada | Tecnologia |
|--------|-----------|
| Linguagem | Python 3.11+ |
| Análise | Pandas |
| Visualização (no portfólio) | Matplotlib (Dark Terminal) |

---

## Como rodar

```bash
# 1. Clone o repo
git clone https://github.com/Jair-pc/pandas_deteccao_fraudes.git
cd pandas_deteccao_fraudes

# 2. Baixe o dataset do Kaggle e coloque o fraudTrain.csv aqui
#    https://www.kaggle.com/datasets/kartik2112/fraud-detection

# 3. Instale dependências
pip install pandas

# 4. Execute
python analise_fraudes.py
```

---

## Resultados

A análise mostra que:

| Achado | Valor |
|---|---|
| Taxa de fraude global | ~0,52% |
| Total de transações | ~1,3 milhão |
| Categorias com taxa mais alta | `shopping_net`, `misc_net`, `grocery_pos` lideram (taxa &gt;1%) |
| Valor médio (fraude vs normal) | Fraude geralmente movimenta valores diferentes de transações comuns |

> Esta análise é base para um modelo de classificação que precisará tratar o desbalanceio (SMOTE, class_weight, ou under-sampling).

---

## Estrutura

```
.
├── analise_fraudes.py   # análise principal (Pandas)
├── README.md            # este arquivo
└── (fraudTrain.csv)     # dataset — baixar do Kaggle separadamente
```

---

## O que esse projeto demonstra

- Trabalho com **datasets grandes** (1,3M linhas) usando dtypes compactos (`category`, `int8`, `float32`)
- Análise descritiva pré-modelagem em problema **desbalanceado**
- `groupby` + agregação condicional para identificar concentração de risco
- Reporte honesto: nada é inventado, métricas saem direto do dataset

---

## Autor

**Jair Pereira da Silva Júnior** — Analista de Dados
GitHub: [@Jair-pc](https://github.com/Jair-pc) · [Portfólio](https://github.com/Jair-pc/portfolio_site)
