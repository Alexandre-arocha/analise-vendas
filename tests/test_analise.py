import os
import sys
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

import analise_vendas as av

CSV = os.path.join(os.path.dirname(__file__), "..", "dados", "vendas.csv")


class TestAnalise(unittest.TestCase):
    def setUp(self):
        self.linhas = av.carregar_csv(CSV)

    def test_colunas_numericas(self):
        self.assertEqual(
            av.colunas_numericas(self.linhas),
            ["investimento_marketing", "clientes", "receita"],
        )

    def test_descrever(self):
        d = av.descrever([1, 2, 3, 4, 5])
        self.assertEqual(d["media"], 3)
        self.assertEqual(d["mediana"], 3)
        self.assertEqual(d["min"], 1)
        self.assertEqual(d["max"], 5)

    def test_outliers(self):
        self.assertEqual(av.outliers_iqr([10, 11, 12, 13, 12, 11, 100]), [100])
        self.assertEqual(av.outliers_iqr([1, 2, 3, 4, 5]), [])

    def test_agrupar(self):
        g = av.agrupar(self.linhas, "regiao", "clientes")
        self.assertEqual(set(g), {"Sul", "Sudeste", "Nordeste"})
        self.assertEqual(g["Sul"][2], 8)

    def test_relatorio(self):
        r = av.relatorio(self.linhas, "investimento_marketing", "receita", "regiao")
        self.assertIn("correlação de Pearson", r)
        self.assertIn("34500.0", r)  # outlier proposital no dataset


if __name__ == "__main__":
    unittest.main()
