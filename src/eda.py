"""
Análise exploratória (EDA) do dataset Diabetes Risk Prediction
(Kaggle: mansiaggarwal88/diabetes-risk-prediction).

Cobre a secção 3.1 do enunciado e a parte de distribuições/correlações da 3.3:
  - dimensões, tipos de variáveis, valores em falta e duplicados
  - balanço das classes (low / medium / high)
  - distribuições das features (globais e por classe)
  - correlação de Pearson e Spearman entre features (pares muito correlacionados)
  - teste de Kruskal-Wallis por feature (numéricas) e qui-quadrado (categóricas)

Divulgação de IA generativa (exigida pelo enunciado): este script foi escrito
com a ajuda de um assistente de IA (Claude, Anthropic) e revisto pelos autores.

Uso:
    python src/eda.py --data data/<ficheiro>.csv [--target <coluna>]
Saídas: figures/*.png e results/*.csv, results/eda_summary.md
"""
import argparse
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import seaborn as sns
from scipy import stats

ROOT = Path(__file__).resolve().parents[1]
FIG = ROOT / "figures"
RES = ROOT / "results"
CLASS_ORDER = ["low", "medium", "high"]


def find_target(df, target):
    if target:
        return target
    for c in df.columns:
        if "risk" in c.lower() and df[c].nunique() <= 5:
            return c
    cands = [c for c in df.columns if df[c].nunique() == 3]
    return cands[-1]


def order_classes(values):
    vals = list(pd.unique(values))
    low = {str(v).lower(): v for v in vals}
    for order in (CLASS_ORDER, ["low", "moderate", "high"]):
        if all(k in low for k in order):
            return [low[k] for k in order]
    return sorted(vals, key=str)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--data", required=True)
    ap.add_argument("--target", default=None)
    args = ap.parse_args()
    FIG.mkdir(exist_ok=True)
    RES.mkdir(exist_ok=True)
    sns.set_theme(style="whitegrid", context="paper")

    df = pd.read_csv(args.data)
    target = find_target(df, args.target)
    classes = order_classes(df[target])
    palette = dict(zip(classes, ["#4C72B0", "#DD8452", "#C44E52"]))

    # Colunas identificadoras (um valor distinto por linha) não são features
    id_cols = [c for c in df.columns if c != target and df[c].nunique() == len(df)
               and (df[c].dtype == object or "id" in c.lower())]
    feats = [c for c in df.columns if c not in id_cols + [target]]
    num = [c for c in feats if pd.api.types.is_numeric_dtype(df[c]) and df[c].nunique() > 2]
    binary = [c for c in feats if df[c].nunique() == 2]
    cat = [c for c in feats if c not in num + binary]

    out = []
    out.append(f"# Resumo da EDA\n\nFicheiro: `{Path(args.data).name}`  \n"
               f"Linhas: {len(df)}  Colunas: {df.shape[1]}  Alvo: `{target}`  \n"
               f"Identificadores ignorados: {id_cols or 'nenhum'}\n")

    # ---- Tipos, missing, duplicados
    info = pd.DataFrame({
        "dtype": df.dtypes.astype(str),
        "n_unique": df.nunique(),
        "missing": df.isna().sum(),
        "missing_%": (df.isna().mean() * 100).round(2),
    })
    info["tipo"] = ["alvo" if c == target else "id" if c in id_cols else
                    "numérica" if c in num else "binária" if c in binary else "categórica"
                    for c in info.index]
    info.to_csv(RES / "feature_info.csv")
    out.append("## Tipos e valores em falta\n\n" + info.to_markdown() + "\n")
    out.append(f"Linhas duplicadas: {df.duplicated().sum()}"
               f" (ignorando ids: {df.drop(columns=id_cols).duplicated().sum()})\n")

    # ---- Padrão dos valores em falta: taxa de missing por classe e por outras variáveis
    miss_cols = [c for c in df.columns if df[c].isna().any()]
    if miss_cols:
        age_grp = pd.cut(df[[c for c in num if "age" in c.lower()][0]], [0, 40, 60, 200],
                         labels=["<=40", "41-60", ">60"]) if any("age" in c.lower() for c in num) else None
        parts = []
        for by in [target] + [c for c in cat + binary if c not in miss_cols and df[c].nunique() <= 4]:
            t = df[miss_cols].isna().groupby(df[by]).mean().mul(100).round(1)
            t.index = [f"{by}={i}" for i in t.index]; parts.append(t)
        if age_grp is not None:
            t = df[miss_cols].isna().groupby(age_grp, observed=True).mean().mul(100).round(1)
            t.index = [f"idade {i}" for i in t.index]; parts.append(t)
        mtab = pd.concat(parts)
        mtab.to_csv(RES / "missing_patterns.csv")
        out.append("### Percentagem de valores em falta por grupo\n\n"
                   "Ajuda a perceber se a falta é aleatória (MCAR) ou depende de outras variáveis.\n\n"
                   + mtab.to_markdown() + "\n")

    # ---- Balanço das classes
    counts = df[target].value_counts().reindex(classes)
    pct = (counts / counts.sum() * 100).round(2)
    out.append("## Balanço das classes\n\n" +
               pd.DataFrame({"n": counts, "%": pct}).to_markdown() + "\n")
    fig, ax = plt.subplots(figsize=(4, 3))
    ax.bar([str(c) for c in classes], counts.values, color=[palette[c] for c in classes])
    for i, (n, p) in enumerate(zip(counts.values, pct.values)):
        ax.text(i, n, f"{n}\n({p}%)", ha="center", va="bottom", fontsize=8)
    ax.set_ylabel("Nº de pacientes")
    ax.set_title("Distribuição das classes")
    ax.margins(y=0.2)
    fig.tight_layout(); fig.savefig(FIG / "class_balance.png", dpi=200); plt.close(fig)

    # ---- Estatísticas descritivas
    desc = df[num].describe().T
    desc["skew"] = df[num].skew()
    desc["kurtosis"] = df[num].kurt()
    desc.round(3).to_csv(RES / "describe_numeric.csv")
    out.append("## Estatísticas descritivas (numéricas)\n\n" + desc.round(2).to_markdown() + "\n")
    by_class = df.groupby(target)[num].median().reindex(classes).T
    by_class.round(3).to_csv(RES / "median_by_class.csv")
    out.append("### Mediana por classe\n\n" + by_class.round(2).to_markdown() + "\n")

    # ---- Distribuições (histogramas por classe + boxplots)
    if num:
        n = len(num); ncol = 4; nrow = int(np.ceil(n / ncol))
        fig, axes = plt.subplots(nrow, ncol, figsize=(4 * ncol, 2.8 * nrow))
        for ax, c in zip(np.ravel(axes), num):
            sns.histplot(data=df, x=c, hue=target, hue_order=classes, palette=palette,
                         element="step", stat="density", common_norm=False, ax=ax, bins=40)
            ax.set_title(c); ax.set_xlabel("")
        for ax in np.ravel(axes)[n:]:
            ax.remove()
        fig.tight_layout(); fig.savefig(FIG / "hist_by_class.png", dpi=150); plt.close(fig)

        fig, axes = plt.subplots(nrow, ncol, figsize=(4 * ncol, 2.8 * nrow))
        for ax, c in zip(np.ravel(axes), num):
            sns.boxplot(data=df, x=target, y=c, order=classes, palette=palette,
                        hue=target, legend=False, ax=ax, fliersize=1)
            ax.set_title(c); ax.set_xlabel(""); ax.set_ylabel("")
        for ax in np.ravel(axes)[n:]:
            ax.remove()
        fig.tight_layout(); fig.savefig(FIG / "box_by_class.png", dpi=150); plt.close(fig)

    # ---- Categóricas / binárias por classe
    catb = binary + cat
    if catb:
        n = len(catb); ncol = 4; nrow = int(np.ceil(n / ncol))
        fig, axes = plt.subplots(nrow, ncol, figsize=(4 * ncol, 2.8 * nrow), squeeze=False)
        for ax, c in zip(np.ravel(axes), catb):
            ct = pd.crosstab(df[c], df[target], normalize="index").reindex(columns=classes)
            ct.plot(kind="bar", stacked=True, ax=ax, color=[palette[k] for k in classes],
                    legend=False, width=0.8)
            ax.set_title(c); ax.set_xlabel("")
            ax.tick_params(axis="x", rotation=90 if ct.shape[0] > 4 else 0, labelsize=7)
        np.ravel(axes)[0].legend(title=target, fontsize=7)
        for ax in np.ravel(axes)[n:]:
            ax.remove()
        fig.tight_layout(); fig.savefig(FIG / "categorical_by_class.png", dpi=150); plt.close(fig)

    # ---- Correlações (features numéricas + binárias codificadas 0/1)
    enc = df[feats].copy()
    for c in binary + cat:
        enc[c] = enc[c].astype("category").cat.codes
    enc_num = enc[num + binary]
    for method in ["pearson", "spearman"]:
        corr = enc_num.corr(method=method)
        corr.round(3).to_csv(RES / f"corr_{method}.csv")
        fig, ax = plt.subplots(figsize=(0.55 * len(corr) + 2, 0.5 * len(corr) + 1.5))
        mask = np.triu(np.ones_like(corr, dtype=bool), k=1)
        sns.heatmap(corr, mask=mask, cmap="RdBu_r", vmin=-1, vmax=1, center=0,
                    annot=True, fmt=".2f", annot_kws={"size": 6}, square=True, ax=ax,
                    cbar_kws={"shrink": 0.7})
        ax.set_title(f"Correlação de {method.capitalize()}")
        fig.tight_layout(); fig.savefig(FIG / f"corr_{method}.png", dpi=200); plt.close(fig)
    corr = enc_num.corr(method="spearman")
    pairs = (corr.where(np.triu(np.ones_like(corr, dtype=bool), k=1)).stack()
             .rename("rho").rename_axis(["feature_1", "feature_2"]).reset_index())
    pairs["abs"] = pairs["rho"].abs()
    pairs = pairs.sort_values("abs", ascending=False)
    pairs.drop(columns="abs").round(3).to_csv(RES / "corr_pairs_spearman.csv", index=False)
    out.append("## Pares de features mais correlacionados (Spearman, top 10)\n\n" +
               pairs.head(10).drop(columns="abs").round(3).to_markdown(index=False) + "\n")

    # Correlação de cada feature com o alvo ordinal (low=0, medium=1, high=2)
    y_ord = df[target].map({c: i for i, c in enumerate(classes)})
    tcorr = enc_num.apply(lambda s: stats.spearmanr(s, y_ord, nan_policy="omit")[0])
    tcorr = tcorr.reindex(tcorr.abs().sort_values(ascending=False).index)

    # ---- Kruskal-Wallis (numéricas) e qui-quadrado (binárias/categóricas)
    rows = []
    k = len(classes); N = len(df)
    for c in num:
        groups = [df.loc[df[target] == g, c].dropna() for g in classes]
        H, p = stats.kruskal(*groups)
        eps2 = (H - k + 1) / (N - k)  # tamanho de efeito epsilon^2 (eta^2_H)
        rows.append({"feature": c, "teste": "Kruskal-Wallis", "estatística": H,
                     "p_value": p, "efeito": max(eps2, 0), "medida_efeito": "eta²_H"})
    for c in binary + cat:
        ct = pd.crosstab(df[c], df[target])
        chi2, p, dof, _ = stats.chi2_contingency(ct)
        v = np.sqrt(chi2 / (N * (min(ct.shape) - 1)))
        rows.append({"feature": c, "teste": "Qui-quadrado", "estatística": chi2,
                     "p_value": p, "efeito": v, "medida_efeito": "Cramér V"})
    kw = pd.DataFrame(rows)
    kw["spearman_alvo"] = kw["feature"].map(tcorr)
    kw = kw.sort_values(["teste", "estatística"], ascending=[True, False])
    kw.to_csv(RES / "feature_tests.csv", index=False)
    show = kw.copy()
    show["p_value"] = show["p_value"].map(lambda x: f"{x:.2e}")
    out.append("## Testes de associação com a classe\n\n"
               "Kruskal-Wallis para numéricas, qui-quadrado para binárias/categóricas. "
               "Ordenado pela estatística dentro de cada teste.\n\n" +
               show.round(4).to_markdown(index=False) + "\n")

    kwn = kw[kw["teste"] == "Kruskal-Wallis"]
    if len(kwn):
        fig, ax = plt.subplots(figsize=(5, 0.3 * len(kwn) + 1))
        ax.barh(kwn["feature"][::-1], kwn["estatística"][::-1], color="#4C72B0")
        ax.set_xlabel("Estatística H de Kruskal-Wallis")
        ax.set_title("Ranking de features (Kruskal-Wallis)")
        fig.tight_layout(); fig.savefig(FIG / "kruskal_ranking.png", dpi=200); plt.close(fig)

    (RES / "eda_summary.md").write_text("\n".join(out), encoding="utf-8")
    print("\n".join(out))


if __name__ == "__main__":
    main()
