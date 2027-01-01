# Manutenção Preditiva — Granularização de Informações

> **Autor:** Carlos Eduardo Azevedo Rodrigues — Nova Andradina–MS. **O que é:** amostra pública de proposta de manutenção preditiva: conectar vibração, notas de manutenção e ERP.


**Conectando vibração, notas de manutenção e ERP**

Camada inteligente que transforma notas de manutenção e dados de vibração — que já existem na planta — em informações granulares, acionáveis e integradas ao ERP, criando um ciclo contínuo de previsão, ação e aprendizado sem interromper a operação.

![Fluxo completo do projeto](assets/fluxo-completo.jpg)

> **Status:** proposta/documentação para revisão, discussão e validação de piloto (dezembro de 2026). Este repositório é uma **amostra pública limitada**: documentação, fluxograma e exemplo sintético de extração. Não contém código de produção, modelo treinado, ontologia completa nem integração real com ERP/plataforma de vibração.

## O problema

Plantas industriais já monitoram vibração e registram intervenções. O que falta é a ligação confiável entre:

- o **sinal** — evento/anomalia de vibração; e
- a **verdade de chão** — a nota que o técnico registra ao executar o serviço.

Sem essa ligação, o modelo não aprende com o desfecho real, o alerta perde credibilidade e o ERP continua com histórico incompleto ou difícil de analisar.

## A solução em duas fases

### 1. Preparação / histórico — uma vez ou por temporada/safra

1. Importar dados de vibração e Ordens de Serviço (OS) do ERP.
2. Normalizar ativos e extrair estrutura das notas: componente, modo de falha, ação e confirmação.
3. Correlacionar vibração + notas por ativo e janela de tempo.
4. Gerar baseline por ativo/componente e validar com Engenharia/Manutenção.

### 2. Operação contínua — diária

1. Plataforma de vibração detecta condição anômala e gera alerta com contexto do ativo.
2. Sistema cria ou enriquece a OS no ERP com vibração, tendências, histórico e recomendações.
3. Técnico executa o serviço e registra a nota normalmente.
4. Sistema extrai a estrutura da nota e pede confirmação rápida ao técnico.
5. Confirmação atualiza modelo, histórico de casos e indicadores no ERP.

O retorno confirmado pelo técnico fecha o ciclo: **prever → agir → confirmar → aprender**.

## Papéis — quem faz o quê

| Papel | Responsabilidade |
|---|---|
| Sistema | Automação, extração, correlação e inteligência |
| Técnico | Execução do serviço e confirmação rápida |
| ERP | Transações, OS e registro oficial |
| Plataforma de vibração | Monitoramento e análise do sinal |

Princípio de usabilidade: **não adicionar carga relevante ao técnico**. Ele registra como já registra; o sistema estrutura e pede apenas uma confirmação rápida.

## Diferencial

O mercado oferece peças importantes — plataformas de vibração/condição, CMMS/EAM e extratores genéricos de documentos. A proposta aqui é a ligação específica e leve entre:

**vibração + nota não estruturada + confirmação do técnico + escrita estruturada de volta no ERP**,

sem substituir os sistemas que a planta já usa.

Aplicável, em tese, a usinas de cana, mineração, papel e celulose, siderurgia, energia e outras indústrias de processo com ativos críticos. A aplicabilidade real depende de piloto, qualidade dos dados e mapeamento dos sistemas da planta.

## Metas iniciais — não são resultados comprovados

As metas abaixo são hipóteses de piloto a validar contra baseline, não promessa comercial:

| Resultado | Meta inicial |
|---|---:|
| Redução de paradas não planejadas | 15–30% |
| Acerto dos alertas de vibração | > 75% |
| OS com falha estruturada | > 70% |
| Payback | < 12 meses |

Score composto proposto (0–100): 40% redução de downtime, 25% acerto dos alertas, 20% OS estruturadas e 15% adoção/confirmações. Ver [METODOLOGIA.md](METODOLOGIA.md).

## Segurança e limites

- Dados sensíveis devem ficar em ambiente controlado da planta ou nuvem privada do cliente.
- Integrações por APIs autenticadas, mínimo privilégio, criptografia em trânsito/repouso e logs de auditoria.
- Conformidade com LGPD e requisitos OT/IT aplicáveis.
- Amostra pública só com exemplos sintéticos/anonimizados.
- O sistema não decide sozinho parada, troca ou intervenção crítica: alerta e recomendação passam pela equipe responsável.
- Qualidade da nota, identificação do ativo e janela de correlação podem gerar associação errada; por isso a confirmação humana é parte do desenho.

## Estrutura do repositório

```text
.
├── README.md
├── METODOLOGIA.md          # método, indicadores, usabilidade e confiabilidade
├── TESTES.md               # plano e registro de testes da amostra
├── assets/
│   └── fluxo-completo.jpg
├── docs/
│   └── Solucao_Manutencao_Preditiva_Completa.docx
├── examples/
│   └── notas-sinteticas.json
├── src/
│   └── extrator_amostra.py # demonstração sintética, não é o motor real
└── tests/
    └── test_extrator_amostra.py
```

## Executar a amostra

Requer Python 3.10+; sem dependências externas.

```bash
python3 src/extrator_amostra.py
python3 -m unittest discover -s tests -v
```

A amostra extrai, por regras simples e transparentes, componente/modo de falha/ação de notas sintéticas e correlaciona um alerta ao ativo. Ela demonstra o formato de saída — **não** substitui NLP/modelo, ontologia de manutenção nem validação em planta.

## Próximos passos de piloto

1. Revisar esta documentação com Manutenção/Engenharia.
2. Escolher ativos críticos e período de baseline (proposto: 6–12 meses).
3. Mapear ERP, plataforma de vibração, IDs de ativos e qualidade das notas.
4. Definir janela de correlação, taxonomia de falha e fluxo de confirmação.
5. Rodar piloto controlado, medir contra baseline e só então projetar ROI específico.

## Autoria e uso

Idealizador/autor: **Carlos Eduardo Azevedo Rodrigues** — Gestão da Tecnologia da Informação, UNIFRAN (2017); experiência no PIBID/UEMS e mecânica de veículos leves.

Amostra pública para discussão e validação. Direitos reservados: não usar comercialmente, vender ou apresentar como sistema completo sem autorização do autor. O motor de extração, modelos, ontologias, integrações e lógica de negócio do sistema real permanecem privados, conforme o documento original.
