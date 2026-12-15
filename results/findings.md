# Conclusões da análise exploratória (notas para o relatório)

Gerado a partir de `src/eda.py` sobre `diabetes_risk.csv` (Kaggle). Tabelas completas em `results/eda_summary.md`.

## 1. Estrutura do dataset
- 15 000 pacientes, 19 colunas: `patient_id` (identificador, a remover), 17 features e o alvo `diabetes_risk`.
- 9 features numéricas (age, bmi, hours_sleep_per_night, stress_level, fasting_blood_sugar, hba1c_level, blood_pressure_systolic/diastolic, waist_circumference_cm).
- 8 categóricas: family_history_diabetes (binária), gender, city (18 cidades), physical_activity_level e income_bracket (ordinais), diet_type, smoking_status, alcohol_consumption (nominais/ordinais). Precisam de codificação (one-hot ou ordinal) antes de classificadores como Distância Mínima, LDA, Bayes, kNN e SVM.
- Sem linhas duplicadas.

## 2. Classes desequilibradas
- Low 60 % (9000), Moderate 25 % (3750), High 15 % (2250). Nota: a classe intermédia chama-se "Moderate", não "medium".
- Implicações: partição estratificada (treino/validação/teste), métricas por classe e macro (F1, sensibilidade, especificidade), e não usar a accuracy sozinha (prever sempre "Low" dá 60 %). Considerar `class_weight` ou reamostragem.
- O alvo é ordinal (Low < Moderate < High): os erros Low↔High são piores do que Low↔Moderate, o que vale a pena discutir na análise dos erros.

## 3. Valores em falta
- alcohol_consumption: 25,3 % em falta, e **não é aleatório**: 41 % nas mulheres vs 10 % nos homens, 44 % acima dos 60 anos vs ~24 % abaixo. Não depende da classe.
- smoking_status (3,2 %) e income_bracket (3,1 %): taxa igual em todos os grupos, compatível com falta completamente aleatória (MCAR).
- Sugestão: imputar a moda nas duas MCAR; para o álcool, tratar "em falta" como categoria própria (ou descartar a feature, ver ponto 5). Imputar sempre só com dados de treino.

## 4. Distribuições
- fasting_blood_sugar e hba1c_level são assimétricas à direita (skew ≈ 0,9, curtose ≈ 2) com cauda longa na classe High (até 400 mg/dL e 13,4 %). bmi e waist também ligeiramente assimétricas.
- A pressão arterial mostra **preferência de dígitos**: picos em múltiplos de 10 (80, 90, 120, 140…), típico de medições arredondadas. hours_sleep agrupa em horas inteiras/meias; stress_level é inteiro 1–10.
- Escalas muito diferentes entre features (ex.: FBS ~170 vs HbA1c ~7): normalizar (z-score) é obrigatório para kNN, SVM, Distância Mínima e PCA.
- Valores clinicamente pouco realistas (dataset sintético): a mediana de glicemia em jejum da classe "Low" é 150 mg/dL, acima do limiar clínico de diabetes (126). Vale a pena referir como limitação.
- Testes não paramétricos (Kruskal-Wallis) justificam-se pelas distribuições não normais e discretas.

## 5. Relevância das features (Kruskal-Wallis / qui-quadrado)
Ranking (efeito η²_H para numéricas, V de Cramér para categóricas):
1. fasting_blood_sugar (H = 8073, η² = 0,54) e hba1c_level (H = 7817, η² = 0,52): de longe as mais discriminativas, separação clara entre as 3 classes.
2. age (0,089), bmi (0,079), waist (0,068), BP sistólica (0,046), BP diastólica (0,028): efeito moderado/fraco.
3. family_history_diabetes (V = 0,16) e physical_activity_level (V = 0,12): efeito pequeno mas real.
4. stress_level (0,011), hours_sleep (0,002), city (V = 0,04, p = 0,018), income (V = 0,03): estatisticamente significativos pela dimensão da amostra mas com efeito desprezável.
5. smoking_status, diet_type, gender, alcohol_consumption: **sem associação** (p > 0,25). Candidatas a remover.

Lembrete: com n = 15 000 quase tudo dá p < 0,05; usar o tamanho do efeito para decidir, não só o p-value.

## 6. Correlações e redundância
- bmi ↔ waist_circumference_cm: ρ = 0,93. Redundantes; manter uma (bmi tem efeito ligeiramente maior).
- fasting_blood_sugar ↔ hba1c_level: ρ = 0,89. Muito correlacionadas, mas ambas são as features mais fortes; testar com uma e com as duas.
- age ↔ BP sistólica 0,47; stress ↔ sono −0,37; o resto abaixo de 0,35.
- Esta redundância explica porque PCA/LDA podem comprimir bem; com 3 classes, a LDA dá no máximo 2 componentes.
- physical_activity_level aparece associada ao risco, mas provavelmente de forma indireta via BMI (sedentários têm BMI maior), bom ponto para a análise de causalidade.

## 7. Nota sobre o ficheiro do Kaggle
O zip do Kaggle inclui `generate_dataset.py`, o script que gerou os dados sintéticos. Mostra que o risco foi definido a partir de age, bmi, family_history, hba1c e FBS (com interações e ruído) e cortado nos percentis 60/85, o que confirma os resultados acima. Se o usarem no relatório, citem-no como fonte e não como algo descoberto pela EDA.
