# Resumo da EDA

Ficheiro: `diabetes_risk.csv`  
Linhas: 15000  Colunas: 19  Alvo: `diabetes_risk`  
Identificadores ignorados: ['patient_id']

## Tipos e valores em falta

|                          | dtype   |   n_unique |   missing |   missing_% | tipo       |
|:-------------------------|:--------|-----------:|----------:|------------:|:-----------|
| patient_id               | int64   |      15000 |         0 |        0    | id         |
| age                      | int64   |         58 |         0 |        0    | numérica   |
| gender                   | str     |          3 |         0 |        0    | categórica |
| city                     | str     |         18 |         0 |        0    | categórica |
| bmi                      | float64 |        239 |         0 |        0    | numérica   |
| family_history_diabetes  | str     |          2 |         0 |        0    | binária    |
| physical_activity_level  | str     |          3 |         0 |        0    | categórica |
| diet_type                | str     |          4 |         0 |        0    | categórica |
| smoking_status           | str     |          3 |       472 |        3.15 | categórica |
| alcohol_consumption      | str     |          3 |      3788 |       25.25 | categórica |
| hours_sleep_per_night    | float64 |         73 |         0 |        0    | numérica   |
| stress_level             | int64   |         10 |         0 |        0    | numérica   |
| fasting_blood_sugar      | int64   |        273 |         0 |        0    | numérica   |
| hba1c_level              | float64 |         71 |         0 |        0    | numérica   |
| blood_pressure_systolic  | int64   |         89 |         0 |        0    | numérica   |
| blood_pressure_diastolic | int64   |         58 |         0 |        0    | numérica   |
| waist_circumference_cm   | float64 |        614 |         0 |        0    | numérica   |
| income_bracket           | str     |          3 |       463 |        3.09 | categórica |
| diabetes_risk            | str     |          3 |         0 |        0    | alvo       |

Linhas duplicadas: 0 (ignorando ids: 0)

### Percentagem de valores em falta por grupo

Ajuda a perceber se a falta é aleatória (MCAR) ou depende de outras variáveis.

|                                   |   smoking_status |   alcohol_consumption |   income_bracket |
|:----------------------------------|-----------------:|----------------------:|-----------------:|
| diabetes_risk=High                |              3.1 |                  24.7 |              3.9 |
| diabetes_risk=Low                 |              3   |                  25.3 |              3   |
| diabetes_risk=Moderate            |              3.4 |                  25.4 |              2.9 |
| gender=Female                     |              3.2 |                  41.3 |              3.1 |
| gender=Male                       |              3.1 |                  10.3 |              3   |
| gender=Other                      |              5.2 |                  17.6 |              3.9 |
| physical_activity_level=Active    |              3.1 |                  25.1 |              3   |
| physical_activity_level=Moderate  |              2.8 |                  24.8 |              3.4 |
| physical_activity_level=Sedentary |              3.5 |                  25.9 |              2.8 |
| diet_type=Non-Vegetarian          |              3.1 |                  24.9 |              2.9 |
| diet_type=Pescatarian             |              5.4 |                  24   |              2.5 |
| diet_type=Vegan                   |              3.8 |                  20.6 |              5.2 |
| diet_type=Vegetarian              |              3   |                  26   |              3.2 |
| family_history_diabetes=No        |              3.3 |                  25   |              2.9 |
| family_history_diabetes=Yes       |              2.8 |                  25.7 |              3.4 |
| idade <=40                        |              3   |                  24.6 |              3.1 |
| idade 41-60                       |              3.2 |                  24.3 |              3.1 |
| idade >60                         |              3.1 |                  43.5 |              3   |

## Balanço das classes

| diabetes_risk   |    n |   % |
|:----------------|-----:|----:|
| Low             | 9000 |  60 |
| Moderate        | 3750 |  25 |
| High            | 2250 |  15 |

## Estatísticas descritivas (numéricas)

|                          |   count |   mean |   std |   min |   25% |   50% |   75% |   max |   skew |   kurtosis |
|:-------------------------|--------:|-------:|------:|------:|------:|------:|------:|------:|-------:|-----------:|
| age                      |   15000 |  44.33 | 10.38 |  18   |  38   |  45   |  52   |  80   |  -0.33 |      -0.19 |
| bmi                      |   15000 |  23.06 |  4.05 |  15   |  20.1 |  22.7 |  25.6 |  40.8 |   0.52 |       0.23 |
| hours_sleep_per_night    |   15000 |   7.31 |  1.11 |   3   |   6.7 |   7   |   8   |  12   |  -0.01 |      -0    |
| stress_level             |   15000 |   5.94 |  2.15 |   1   |   4   |   6   |   7   |  10   |  -0.1  |      -0.49 |
| fasting_blood_sugar      |   15000 | 168.79 | 38.37 |  72   | 145   | 165   | 189   | 400   |   0.85 |       2.07 |
| hba1c_level              |   15000 |   6.88 |  0.84 |   4.8 |   6.3 |   6.8 |   7.3 |  13.4 |   0.88 |       2.08 |
| blood_pressure_systolic  |   15000 | 139.5  | 12.66 |  80   | 130   | 140   | 150   | 200   |  -0.01 |       0.01 |
| blood_pressure_diastolic |   15000 |  86.26 |  8.39 |  50   |  80   |  88   |  90   | 120   |   0.04 |      -0.02 |
| waist_circumference_cm   |   15000 | 100.21 | 10.76 |  73.2 |  92.5 |  99.3 | 106.9 | 148.2 |   0.48 |       0.23 |

### Mediana por classe

|                          |   Low |   Moderate |   High |
|:-------------------------|------:|-----------:|-------:|
| age                      |  43   |       48   |   50   |
| bmi                      |  21.8 |       23.8 |   24.8 |
| hours_sleep_per_night    |   7   |        7   |    7   |
| stress_level             |   6   |        6   |    6   |
| fasting_blood_sugar      | 150   |      182   |  220   |
| hba1c_level              |   6.5 |        7.2 |    8   |
| blood_pressure_systolic  | 140   |      140   |  144   |
| blood_pressure_diastolic |  84   |       90   |   90   |
| waist_circumference_cm   |  97.2 |      102   |  104.5 |

## Pares de features mais correlacionados (Spearman, top 10)

| feature_1                | feature_2                |    rho |
|:-------------------------|:-------------------------|-------:|
| bmi                      | waist_circumference_cm   |  0.929 |
| fasting_blood_sugar      | hba1c_level              |  0.894 |
| age                      | blood_pressure_systolic  |  0.466 |
| hours_sleep_per_night    | stress_level             | -0.37  |
| bmi                      | blood_pressure_systolic  |  0.334 |
| blood_pressure_systolic  | waist_circumference_cm   |  0.314 |
| bmi                      | blood_pressure_diastolic |  0.299 |
| age                      | blood_pressure_diastolic |  0.291 |
| blood_pressure_diastolic | waist_circumference_cm   |  0.28  |
| bmi                      | fasting_blood_sugar      |  0.274 |

## Testes de associação com a classe

Kruskal-Wallis para numéricas, qui-quadrado para binárias/categóricas. Ordenado pela estatística dentro de cada teste.

| feature                  | teste          |   estatística |   p_value |   efeito | medida_efeito   |   spearman_alvo |
|:-------------------------|:---------------|--------------:|----------:|---------:|:----------------|----------------:|
| fasting_blood_sugar      | Kruskal-Wallis |     8072.75   | 0         |   0.5382 | eta²_H          |          0.7316 |
| hba1c_level              | Kruskal-Wallis |     7817.12   | 0         |   0.5211 | eta²_H          |          0.7197 |
| age                      | Kruskal-Wallis |     1334.17   | 1.94e-290 |   0.0888 | eta²_H          |          0.2975 |
| bmi                      | Kruskal-Wallis |     1192.56   | 1.09e-259 |   0.0794 | eta²_H          |          0.282  |
| waist_circumference_cm   | Kruskal-Wallis |     1015.48   | 3.1e-221  |   0.0676 | eta²_H          |          0.2602 |
| blood_pressure_systolic  | Kruskal-Wallis |      694.543  | 1.52e-151 |   0.0462 | eta²_H          |          0.2151 |
| blood_pressure_diastolic | Kruskal-Wallis |      423.163  | 1.29e-92  |   0.0281 | eta²_H          |          0.1678 |
| stress_level             | Kruskal-Wallis |      162.923  | 4.19e-36  |   0.0107 | eta²_H          |          0.103  |
| hours_sleep_per_night    | Kruskal-Wallis |       30.3272 | 2.6e-07   |   0.0019 | eta²_H          |         -0.045  |
| physical_activity_level  | Qui-quadrado   |      453.49   | 7.65e-97  |   0.1229 | Cramér V        |        nan      |
| family_history_diabetes  | Qui-quadrado   |      402.297  | 4.39e-88  |   0.1638 | Cramér V        |          0.1619 |
| city                     | Qui-quadrado   |       53.4736 | 0.018     |   0.0422 | Cramér V        |        nan      |
| income_bracket           | Qui-quadrado   |       20.2638 | 0.000443  |   0.026  | Cramér V        |        nan      |
| smoking_status           | Qui-quadrado   |        5.3421 | 0.254     |   0.0133 | Cramér V        |        nan      |
| diet_type                | Qui-quadrado   |        4.7018 | 0.583     |   0.0125 | Cramér V        |        nan      |
| gender                   | Qui-quadrado   |        2.6598 | 0.616     |   0.0094 | Cramér V        |        nan      |
| alcohol_consumption      | Qui-quadrado   |        1.3256 | 0.857     |   0.0066 | Cramér V        |        nan      |
