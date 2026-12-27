import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "src"))
from extrator_amostra import correlacionar, extrair  # noqa: E402


class TestExtratorAmostra(unittest.TestCase):
    def test_extrai_componente_falha_acao(self):
        r = extrair("Rolamento com ruído. Substituído rolamento.")
        self.assertEqual(r["componente"], "rolamento")
        self.assertEqual(r["modo_falha"], "ruido")
        self.assertEqual(r["acao"], "substituido")
        self.assertEqual(r["confirmacao_tecnico"], "pendente")

    def test_nota_sem_termos_nao_inventa(self):
        r = extrair("Inspeção visual sem anormalidade.")
        self.assertIsNone(r["componente"])
        self.assertEqual(r["confianca_amostra"], 0.0)

    def test_correlacao_exige_mesmo_ativo(self):
        caso = {"os": "OS-1", "ativo": "A-1", "nota": "Correia frouxa, ajustada.",
                "alerta_vibracao": {"ativo": "B-2"}}
        self.assertEqual(correlacionar(caso)["status"], "sem_correlacao_mesmo_ativo")

    def test_mesmo_ativo_aguarda_confirmacao(self):
        caso = {"os": "OS-2", "ativo": "A-1", "nota": "Correia frouxa, ajustada.",
                "alerta_vibracao": {"ativo": "A-1"}}
        self.assertEqual(correlacionar(caso)["status"], "aguardando_confirmacao")


if __name__ == "__main__":
    unittest.main()
