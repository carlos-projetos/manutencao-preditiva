# Metodologia de execução

## 1. Objetivo

Fechar o ciclo entre sinal de vibração, intervenção real e registro no ERP, transformando nota livre em dado estruturado confirmado, sem trocar ERP/plataforma de vibração e sem aumentar de forma relevante o trabalho do técnico.

## 2. Entradas mínimas

| Entrada | Campos mínimos | Conferência antes do piloto |
|---|---|---|
| Ativos | ID único, nome, área, criticidade, componente pai/filho | IDs duplicados, ativo sem pai, troca de tag |
| OS/notas | ID, ativo, abertura/fechamento, texto, técnico/equipe, status | nota vazia, cópia repetida, data incoerente |
| Vibração | ativo, timestamp, métrica/evento, severidade, tendência | fuso horário, sensor trocado, lacunas |
| Taxonomia | componente, modo de falha, ação, confirmação | sinônimos da planta e termos ambíguos |

Sem ID de ativo confiável e timestamp consistente, correlação automática não deve ser tratada como verdade.

## 3. Fase A — preparação do histórico

1. **Importar** OS e eventos de vibração do período de baseline.
2. **Normalizar** IDs/tags e padronizar nomes de ativos/componentes.
3. **Extrair** da nota: componente, modo de falha, ação executada e evidência/confirmação.
4. **Correlacionar** por ativo + janela de tempo definida com a equipe (janela curta demais perde o desfecho; longa demais associa ruído).
5. **Gerar baseline** por ativo/componente e revisar casos duvidosos com Engenharia/Manutenção.
6. **Congelar baseline** antes do piloto para comparação justa.

## 4. Fase B — operação contínua

1. Alerta de vibração chega com ativo, severidade, tendência e histórico.
2. Sistema cria/enriquece OS no ERP; não apaga nem reescreve o registro oficial sem trilha.
3. Técnico executa e registra a nota no fluxo normal.
4. Extrator propõe estrutura e mostra resumo curto para confirmação rápida: confirmar, corrigir ou rejeitar.
5. Só o confirmado atualiza histórico de casos/modelo/indicadores.
6. Rejeição/correção também é dado: mede erro do extrator e da correlação.

## 5. Indicadores e score

Baseline proposto: 6–12 meses anteriores, quando houver dado utilizável.

| Indicador | Definição operacional |
|---|---|
| Downtime não planejado | horas de parada não planejada dos ativos do piloto |
| Acerto do alerta | alertas confirmados como condição real ÷ alertas avaliados |
| OS estruturada | OS com componente/falha/ação confirmados ÷ OS do piloto |
| Adoção | confirmações respondidas ÷ confirmações solicitadas |

Score composto proposto: `0,40·downtime + 0,25·acerto + 0,20·estruturação + 0,15·adoção`, com cada parcela normalizada 0–100 e fórmula publicada antes do piloto. Meta não é resultado: redução de 15–30%, acerto >75%, OS estruturada >70% e payback <12 meses são hipóteses a testar.

## 6. Usabilidade

- Técnico não preenche taxonomia longa: confirma/corrige uma proposta curta.
- Resumo em linguagem da planta, com ativo/componente/falha/ação visíveis de uma vez.
- Correção em poucos toques; rejeitar é opção legítima, sem punição.
- Alerta enriquecido mostra por que foi gerado: tendência, histórico e recomendação — sem caixa-preta.
- Funcionar no fluxo/dispositivo que a equipe já usa; piloto mede tempo extra por OS.

## 7. Confiabilidade

- **Confirmação humana** antes de aprender com o caso.
- **Trilha de auditoria:** texto original, extração proposta, quem confirmou/corrigiu, quando e o que foi escrito no ERP.
- **Idempotência:** reprocessar o mesmo alerta/OS não duplica OS nem caso de treino.
- **Falha segura:** se integração cair, ERP e operação seguem; fila/reprocessamento sem perder a nota original.
- **Ambiguidade explícita:** baixa confiança vai para revisão, não vira dado estruturado silenciosamente.
- **Versionamento:** taxonomia, regras/modelo e janela de correlação versionados; mudança não reescreve o passado sem registro.
- **Segurança:** mínimo privilégio, APIs autenticadas, criptografia, ambiente controlado/nuvem privada, LGPD e OT/IT.

## 8. Riscos e limites

- Nota pobre ou genérica limita qualquer extrator.
- Correlação por tempo não prova causa; confirmação do técnico/engenharia é o rótulo.
- Sensor mal posicionado/trocado contamina baseline.
- Ativos diferentes com mesma tag quebram a ligação.
- Resultado de um ativo/planta não generaliza automaticamente.
- Amostra pública deste repositório é sintética e não valida desempenho industrial.

## 9. Critério de avanço do piloto

Avançar só se, contra baseline congelado: acerto e estruturação sobem sem aumentar carga do técnico de forma relevante, downtime cai ou é explicado por fatores externos registrados, e a equipe confia no alerta o bastante para usá-lo. Caso contrário, corrigir taxonomia/janela/dados ou encerrar sem escalar.
