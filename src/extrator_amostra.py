"""Amostra sintética e transparente — não é o motor de produção.

Demonstra apenas o formato: nota livre -> estrutura proposta ->
correlação simples com alerta do mesmo ativo -> confirmação humana pendente.
"""
from __future__ import annotations

import json
import unicodedata
from pathlib import Path

COMPONENTES = ("rolamento", "correia", "motor", "bomba", "ventilador", "compressor")
FALHAS = ("ruido", "aquecimento", "frouxa", "vibracao", "desalinhamento", "vazamento")
ACOES = ("substituido", "alinhado", "ajustada", "trocado", "lubrificado", "testado")


def _normalizar(texto: str) -> str:
    sem_acento = unicodedata.normalize("NFKD", texto.lower())
    return "".join(c for c in sem_acento if not unicodedata.combining(c))


def _primeiro(texto: str, termos: tuple[str, ...]) -> str | None:
    achados = [(texto.index(t), t) for t in termos if t in texto]
    return min(achados)[1] if achados else None


def extrair(nota: str) -> dict:
    texto = _normalizar(nota)
    estrutura = {
        "componente": _primeiro(texto, COMPONENTES),
        "modo_falha": _primeiro(texto, FALHAS),
        "acao": _primeiro(texto, ACOES),
    }
    encontrados = sum(v is not None for v in estrutura.values())
    estrutura["confianca_amostra"] = round(encontrados / 3, 2)
    estrutura["confirmacao_tecnico"] = "pendente"  # nunca aprender sem confirmar
    return estrutura


def correlacionar(caso: dict) -> dict:
    alerta = caso.get("alerta_vibracao") or {}
    mesmo_ativo = alerta.get("ativo") == caso.get("ativo")
    return {
        "os": caso["os"],
        "ativo": caso["ativo"],
        "estrutura_proposta": extrair(caso["nota"]),
        "alerta_mesmo_ativo": mesmo_ativo,
        "status": "aguardando_confirmacao" if mesmo_ativo else "sem_correlacao_mesmo_ativo",
    }


def main() -> None:
    caminho = Path(__file__).resolve().parent.parent / "examples" / "notas-sinteticas.json"
    casos = json.loads(caminho.read_text(encoding="utf-8"))
    print(json.dumps([correlacionar(c) for c in casos], ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
