# Diabetes Risk Prediction — Aprendizagem Computacional 2026/27

Classificação do risco de diabetes (low / medium / high) com o dataset
[Diabetes Risk Prediction](https://www.kaggle.com/datasets/mansiaggarwal88/diabetes-risk-prediction)
(15 000 pacientes, 17 features).

## Estrutura
```
data/       CSV do Kaggle (não versionado, ver .gitignore)
src/eda.py  análise exploratória (secções 3.1 e 3.3 do enunciado)
figures/    figuras geradas para o relatório
results/    tabelas (CSV) e resumo da EDA (eda_summary.md)
```

## Como correr
```bash
pip install -r requirements.txt
# descarregar o CSV do Kaggle para data/
python src/eda.py --data data/<ficheiro>.csv
```

## Uso de IA generativa
Partes do código foram desenvolvidas com a ajuda de um assistente de IA
(Claude, Anthropic) e revistas pelos autores, conforme exigido no enunciado.
