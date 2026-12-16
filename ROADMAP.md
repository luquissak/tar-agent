# TAR Agent — Roadmap / Roteiro de Evolução

**Language / Idioma:** [English](#english) | [Português (Brasil)](#português-brasil)

> This is a proposed development roadmap, not a release history or a commitment to delivery dates. Version numbers identify planned increments.  
> Este é um roteiro proposto, não um histórico de releases nem um compromisso com datas. Os números de versão identificam incrementos planejados.

## English

### Purpose and research question

TAR Agent explores how generative AI can support the investigation of sociotechnical networks through Actor-Network Theory (ANT). It extracts human and non-human actants and translations from text and visualizes their relationships.

The roadmap treats **textual fidelity** (whether the extracted entity or relationship is supported by the source) and **epistemological adequacy** (whether its interpretation as an actant or translation is defensible under ANT) as distinct evaluation problems. A valid schema, a confident model response, or a visually coherent graph is not sufficient evidence of either.

Generalized symmetry guides the analysis of heterogeneous entities; it does not mean that every mentioned entity is necessarily an actant. Categories are operational choices that should remain open to critical examination and revision.

### Planned increments

| Increment | Status | Deliverable | Tracking |
| --- | --- | --- | --- |
| v0.1 — Baseline | Code available; runtime validation pending | Text ingestion, Gemini extraction, Pydantic output schemas, Pyvis directed graph, bilingual documentation and MIT license | [Current implementation](README.md) |
| v0.2 — Grounding & traceability | Planned | Document provenance and verifiable evidence for every accepted node and relation | [#1 — Evidence grounding](https://github.com/luquissak/tar-agent/issues/1) |
| v0.3 — Evaluation framework | Planned | Human-annotated golden dataset, metrics, calibrated LLM-as-a-judge and reproducible baseline | [#2 — Evaluation framework](https://github.com/luquissak/tar-agent/issues/2) |
| v0.4 — Human-in-the-loop | Planned | Evidence-based review, correction, uncertainty handling and audit trail | [#3 — Human review](https://github.com/luquissak/tar-agent/issues/3) |
| v0.5 — Observability | Planned | Structured execution traces, quality and operational metrics, privacy-conscious diagnostics | [#4 — Observability](https://github.com/luquissak/tar-agent/issues/4) |

### Scope and acceptance criteria

#### v0.2 — Grounding & traceability

- [ ] Associate actants and directional translations with stable source document IDs, exact excerpts and character offsets.
- [ ] Verify excerpts, schema and endpoint integrity deterministically; preserve source identity in aggregation.
- [ ] Expose provenance in machine-readable output and graph details; reject or explicitly flag unsupported or uncertain extractions.
- [ ] Cover valid and invalid evidence, dangling edges and document identity collisions with automated tests.

#### v0.3 — Evaluation framework

- [ ] Build a versioned golden dataset using public, licensed or synthetic passages, with human annotations and documented matching and adjudication criteria.
- [ ] Report node and edge precision, recall and F1 independently, evidence validity and unsupported-claim rate. Establish a baseline before setting performance thresholds.
- [ ] Evaluate textual grounding separately from ANT interpretive adequacy with a structured LLM-as-a-judge rubric; compare the judge to human annotations and report disagreement.
- [ ] Make evaluations reproducible through dataset, model, prompt, schema and configuration versions.

#### v0.4 — Human-in-the-loop

- [ ] Let human reviewers inspect evidence, accept, correct, reject or mark uncertain nodes and edges and explain their decisions.
- [ ] Preserve original output and review history with versioned corrections; recheck graph integrity following edits.
- [ ] Export reviewed artifacts and approved corrections without compromising held-out evaluation data or exposing private material.

#### v0.5 — Observability

- [ ] Correlate runs and per-document stages using structured events and run identifiers.
- [ ] Capture model/prompt/schema versions, latency, usage when available, failures, retries and validation outcomes; distinguish quality metrics from operational metrics.
- [ ] Provide a local run summary and optional trace export. Keep estimates and unavailable measurements explicit.
- [ ] Never log raw documents, credentials or API keys by default; document retention and telemetry choices.

### Dependencies and definition of done

v0.2 enables v0.3 and the review workflow in v0.4. Basic operational logging can start earlier; v0.5 consolidates it. Each increment should include implementation, tests using non-confidential fixtures, updated documentation and transparent limitations. No model-generated result should be presented as validated simply because it passed schema checks. An increment is not a release until it has been verified and tagged by the maintainer.

### Contributions

Feedback, criticism, and collaboration are welcome through the [GitHub Issues](https://github.com/luquissak/tar-agent/issues). Please provide reproducible examples using public, licensed or synthetic material. The project currently uses the Google GenAI SDK with Gemini, rather than the Google Agent Development Kit; any future framework migration should be evaluated separately.

---

## Português (Brasil)

### Propósito e questão de pesquisa

O TAR Agent explora como a IA generativa pode apoiar a investigação de redes sociotécnicas por meio da Teoria Ator-Rede (TAR). Extrai actantes humanos e não-humanos e translações de textos e visualiza suas relações.

O roteiro distingue **fidelidade textual** (se a entidade ou relação extraída encontra sustentação na fonte) e **adequação epistemológica** (se a interpretação como actante ou translação é defensável segundo a TAR). A validade do schema, a confiança do modelo ou a coerência visual do grafo não constituem evidência suficiente de nenhuma delas.

A simetria generalizada orienta a análise de entidades heterogêneas; não implica que toda entidade mencionada seja necessariamente um actante. As categorias são escolhas operacionais abertas a exame crítico e revisão.

### Incrementos planejados

| Incremento | Situação | Entregável | Acompanhamento |
| --- | --- | --- | --- |
| v0.1 — Baseline | Código disponível; validação da execução pendente | Ingestão de textos, extração com Gemini, schemas Pydantic, grafo Pyvis, documentação bilíngue e licença MIT | [Implementação atual](README.pt-BR.md) |
| v0.2 — Fundamentação e rastreabilidade | Planejado | Proveniência documental e evidências verificáveis para cada nó e relação aceitos | [#1 — Evidências](https://github.com/luquissak/tar-agent/issues/1) |
| v0.3 — Framework de avaliação | Planejado | Conjunto de referência anotado por humanos, métricas, LLM-as-a-judge calibrado e baseline reproduzível | [#2 — Avaliação](https://github.com/luquissak/tar-agent/issues/2) |
| v0.4 — Human-in-the-loop | Planejado | Revisão baseada em evidências, correção, tratamento de incertezas e trilha de auditoria | [#3 — Revisão humana](https://github.com/luquissak/tar-agent/issues/3) |
| v0.5 — Observabilidade | Planejado | Rastreamento estruturado, métricas de qualidade e operação e diagnóstico com proteção de dados | [#4 — Observabilidade](https://github.com/luquissak/tar-agent/issues/4) |

### Escopo e critérios de aceite

#### v0.2 — Fundamentação e rastreabilidade

- [ ] Associar actantes e translações direcionadas a identificadores estáveis de documentos, trechos exatos e offsets de caracteres.
- [ ] Verificar trechos, schema e integridade referencial deterministicamente, preservando a identidade das fontes na agregação.
- [ ] Expor proveniência nas saídas legíveis por máquina e nos detalhes do grafo; rejeitar ou sinalizar expressamente extrações sem suporte ou incertas.
- [ ] Testar evidências válidas e inválidas, arestas sem nós correspondentes e colisões de identidade entre documentos.

#### v0.3 — Framework de avaliação

- [ ] Construir um conjunto de referência versionado com trechos públicos, licenciados ou sintéticos, anotados por humanos, com critérios de correspondência e adjudicação.
- [ ] Reportar precisão, revocação e F1 separadamente para nós e arestas, além da validade das evidências e taxa de afirmações sem suporte. Estabelecer baseline antes de fixar metas.
- [ ] Avaliar separadamente grounding textual e adequação interpretativa à TAR com rubrica estruturada de LLM-as-a-judge; comparar com anotações humanas e reportar divergências.
- [ ] Tornar avaliações reproduzíveis mediante versionamento do dataset, modelo, prompt, schema e configuração.

#### v0.4 — Human-in-the-loop

- [ ] Permitir que revisores humanos inspecionem evidências, aceitem, corrijam, rejeitem ou sinalizem a incerteza de nós e arestas e fundamentem suas decisões.
- [ ] Preservar saída original e histórico de revisão com correções versionadas; verificar novamente a integridade do grafo após alterações.
- [ ] Exportar artefatos revisados e correções aprovadas sem comprometer o conjunto de avaliação reservado nem expor material privado.

#### v0.5 — Observabilidade

- [ ] Correlacionar execuções e etapas por documento com eventos estruturados e identificadores de execução.
- [ ] Registrar versões de modelo/prompt/schema, latência, consumo quando disponível, falhas, tentativas e resultados da validação; distinguir métricas de qualidade e operacionais.
- [ ] Disponibilizar resumo local e exportação opcional de traces; explicitar estimativas e medições indisponíveis.
- [ ] Não registrar documentos brutos, credenciais ou chaves de API por padrão; documentar retenção e escolhas de telemetria.

### Dependências e definição de concluído

A v0.2 fundamenta a v0.3 e o fluxo de revisão na v0.4. O registro operacional básico pode começar antes; a v0.5 o consolida. Cada incremento deve incluir implementação, testes com dados não confidenciais, documentação atualizada e limitações explícitas. Um resultado gerado pelo modelo não deve ser apresentado como validado apenas por ter passado na verificação de schema. Um incremento não é uma release até que seja verificado e identificado por uma tag pelo mantenedor.

### Contribuições

Feedback, críticas e colaboração são bem-vindos nas [GitHub Issues](https://github.com/luquissak/tar-agent/issues). Exemplos reproduzíveis devem usar material público, licenciado ou sintético. O projeto atualmente utiliza o Google GenAI SDK com Gemini, e não o Google Agent Development Kit; eventual migração de framework deve ser avaliada separadamente.
