# Análise de Vendas

Ferramenta de linha de comando em Python para análise estatística de dados de vendas em CSV.
Usa só a biblioteca padrão — nada para instalar.

## O que ela faz

- Estatística descritiva de cada coluna numérica: média, mediana, desvio padrão, mínimo, quartis e máximo
- Detecção de outliers pelo método IQR (1,5 × intervalo interquartil)
- Agrupamento por categoria (total, média e contagem)
- Correlação de Pearson e regressão linear simples entre duas colunas
- Histograma em texto no terminal

## Requisitos

Python 3.10 ou superior.

## Como usar

```bash
python analise_vendas.py dados/vendas.csv
```

Escolhendo as colunas:

```bash
python analise_vendas.py dados/vendas.csv --x clientes --y receita --grupo regiao
```

| Opção     | Padrão                   | Descrição                          |
|-----------|--------------------------|------------------------------------|
| `--x`     | `investimento_marketing` | variável explicativa da regressão  |
| `--y`     | `receita`                | variável analisada                 |
| `--grupo` | `regiao`                 | coluna categórica para agrupamento |

## Exemplo de saída

```
== receita por regiao (total / média / n) ==
  Nordeste         70170.00    8771.25    8
  Sudeste         169450.00   21181.25    8
  Sul              88200.00   11025.00    8

== Relação investimento_marketing -> receita ==
  correlação de Pearson r = 0.944 (R² = 0.891)
  regressão: receita = 8.988 * investimento_marketing - 1451.36
```

O conjunto de exemplo em `dados/vendas.csv` é fictício e tem um outlier proposital (Sudeste, 2025-08).

## Testes

```bash
python -m unittest discover -s tests
```

## Estrutura

```
analise_vendas.py    # código da análise
dados/vendas.csv     # dados de exemplo
tests/               # testes unitários
```
