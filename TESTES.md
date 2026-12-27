# Testes

## Amostra pública (executado em 26/12/2026)

Comandos:

```bash
python3 src/extrator_amostra.py
python3 -m unittest discover -s tests -v
```

Resultado: **4/4 testes aprovados**.

| Caso | Esperado | Resultado |
|---|---|---|
| Nota com rolamento/ruído/substituído | extrai os 3 campos, confirmação pendente | aprovado |
| Nota sem termos da taxonomia | não inventa componente, confiança 0 | aprovado |
| Alerta de outro ativo | sem correlação | aprovado |
| Alerta do mesmo ativo | aguardando confirmação do técnico | aprovado |

Correção feita na revisão: o modo de falha passou a ser o termo que aparece primeiro na nota (antes, "correia frouxa… sem ruído" retornava "ruído"). Negação ("sem ruído") continua sendo limite conhecido da amostra por regras — o sistema real precisa tratar negação/contexto e confirmação humana.

## Teste de mesa do fluxo (documental)

| Cenário | Comportamento exigido |
|---|---|
| Alerta sem OS correspondente | cria OS enriquecida ou fila de revisão, sem duplicar em reprocesso |
| Nota vazia/genérica | baixa confiança, revisão humana, não aprende |
| Técnico rejeita extração | registra rejeição, não atualiza modelo com o caso |
| Técnico corrige componente | vale o corrigido, com trilha da proposta original |
| Dois alertas, mesmo ativo/janela | agrupa/enriquece sem duplicar caso |
| ERP fora do ar | operação segue, fila com reprocessamento idempotente |
| Tag de ativo duplicada | bloqueia correlação automática até saneamento |

## Testes de piloto (a executar na planta)

- Acurácia da extração contra gabarito revisado por Engenharia/Manutenção.
- Precisão da correlação alerta↔OS na janela definida.
- Tempo extra do técnico por confirmação e taxa de adoção.
- Acerto do alerta, OS estruturada e downtime contra baseline congelado.
- Segurança: autenticação, mínimo privilégio, logs, LGPD/OT-IT.

Nenhum teste industrial foi executado ainda; metas do README são hipóteses de piloto.
