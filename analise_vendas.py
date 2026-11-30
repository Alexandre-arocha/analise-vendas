"""Análise estatística de vendas a partir de um CSV.

Uso:
    python analise_vendas.py dados/vendas.csv
    python analise_vendas.py dados/vendas.csv --x investimento_marketing --y receita --grupo regiao
"""
import argparse
import csv
import statistics as st
from collections import defaultdict


def carregar_csv(caminho):
    with open(caminho, newline="", encoding="utf-8") as f:
        linhas = list(csv.DictReader(f))
    if not linhas:
        raise ValueError(f"Arquivo vazio: {caminho}")
    return linhas


def colunas_numericas(linhas):
    numericas = []
    for col in linhas[0]:
        try:
            [float(l[col]) for l in linhas]
            numericas.append(col)
        except (ValueError, TypeError):
            pass
    return numericas


def descrever(valores):
    q1, _, q3 = st.quantiles(valores, n=4)
    return {
        "n": len(valores),
        "media": st.mean(valores),
        "mediana": st.median(valores),
        "desvio": st.stdev(valores),
        "min": min(valores),
        "q1": q1,
        "q3": q3,
        "max": max(valores),
    }


def outliers_iqr(valores):
    """Valores fora de [Q1 - 1.5*IQR, Q3 + 1.5*IQR]."""
    q1, _, q3 = st.quantiles(valores, n=4)
    iqr = q3 - q1
    lo, hi = q1 - 1.5 * iqr, q3 + 1.5 * iqr
    return [v for v in valores if v < lo or v > hi]


def agrupar(linhas, chave, coluna):
    grupos = defaultdict(list)
    for l in linhas:
        grupos[l[chave]].append(float(l[coluna]))
    return {k: (sum(v), st.mean(v), len(v)) for k, v in sorted(grupos.items())}


def histograma(valores, faixas=6, largura=30):
    lo, hi = min(valores), max(valores)
    passo = (hi - lo) / faixas or 1
    contagem = [0] * faixas
    for v in valores:
        contagem[min(int((v - lo) / passo), faixas - 1)] += 1
    maior = max(contagem)
    saida = []
    for i, c in enumerate(contagem):
        a, b = lo + i * passo, lo + (i + 1) * passo
        barra = "#" * round(c / maior * largura)
        saida.append(f"  {a:>10.1f} - {b:<10.1f} | {barra} {c}")
    return "\n".join(saida)


def relatorio(linhas, x=None, y=None, grupo=None):
    nums = colunas_numericas(linhas)
    out = [f"Registros: {len(linhas)}", "", "== Estatística descritiva =="]
    for col in nums:
        valores = [float(l[col]) for l in linhas]
        d = descrever(valores)
        out.append(
            f"{col}: média={d['media']:.2f} mediana={d['mediana']:.2f} "
            f"desvio={d['desvio']:.2f} min={d['min']:.2f} Q1={d['q1']:.2f} "
            f"Q3={d['q3']:.2f} max={d['max']:.2f}"
        )
        fora = outliers_iqr(valores)
        if fora:
            out.append(f"  outliers (IQR): {fora}")

    if grupo and y:
        out += ["", f"== {y} por {grupo} (total / média / n) =="]
        for k, (tot, med, n) in agrupar(linhas, grupo, y).items():
            out.append(f"  {k:<12} {tot:>12.2f} {med:>10.2f} {n:>4}")

    if x and y:
        xs = [float(l[x]) for l in linhas]
        ys = [float(l[y]) for l in linhas]
        r = st.correlation(xs, ys)
        reg = st.linear_regression(xs, ys)
        out += [
            "",
            f"== Relação {x} -> {y} ==",
            f"  correlação de Pearson r = {r:.3f} (R² = {r * r:.3f})",
            f"  regressão: {y} = {reg.slope:.3f} * {x} {'+' if reg.intercept >= 0 else '-'} {abs(reg.intercept):.2f}",
        ]

    if y:
        out += ["", f"== Histograma de {y} ==", histograma([float(l[y]) for l in linhas])]
    return "\n".join(out)


def main():
    p = argparse.ArgumentParser(description="Análise estatística de um CSV de vendas.")
    p.add_argument("arquivo")
    p.add_argument("--x", default="investimento_marketing")
    p.add_argument("--y", default="receita")
    p.add_argument("--grupo", default="regiao")
    a = p.parse_args()
    linhas = carregar_csv(a.arquivo)
    cols = linhas[0].keys()
    for nome in (a.x, a.y, a.grupo):
        if nome not in cols:
            p.error(f"coluna '{nome}' não existe. Colunas: {', '.join(cols)}")
    print(relatorio(linhas, a.x, a.y, a.grupo))


if __name__ == "__main__":
    main()
