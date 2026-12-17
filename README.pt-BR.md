<p align="center"><img src="assets/demo.gif" alt="ARA 1094 demo" width="720"></p>

<p align="center"><img src="assets/logo.svg" alt="ARA 1094 logo" width="120"></p>

# ARA 1094 — Laboratório de Saneamento

**Mova três controles — investimento, cobertura, perdas — e veja os indicadores estimados de saneamento responderem, só na sua máquina.**

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

![CI](https://github.com/allyxzs/ara1094/actions/workflows/ci.yml/badge.svg)

## O que faz

O ARA 1094 simula cenários e experimentos de saneamento: a partir de um ponto de partida (população, cobertura atual de água/esgoto, perdas, tratamento) e três alavancas (investimento por ano, meta de cobertura, meta de perdas num horizonte), estima cobertura final, perdas, falta de verba, pessoas ainda sem atendimento, água economizada ao cortar perdas, esgoto coletado, carga de DBO removida, custo por pessoa recém-atendida e uma nota de 0–100, além da projeção ano a ano. Cenários podem ser comparados e ranqueados.

- Controles-herói (investimento, meta de cobertura, meta de perdas) com indicadores estimados ao vivo e cenários prontos
- Modelo transparente: cada premissa de custo/vazão é uma constante nomeada no código
- Interface trilíngue EN (padrão) / PT / ES com preferência salva
- CLI + API JSON local, demo determinística offline

## Interface

![ARA 1094](assets/print.png)

## Gráfico gerado pelo próprio código

![grafico](assets/grafico.svg)

## Como rodar

Sem dependências externas. (Python 3, só biblioteca padrão)

```bash
./bin/ara1094 demo
./bin/ara1094 simular exemplo/cenario.json
./bin/ara1094 grafico assets/grafico.svg
./bin/ara1094 serve   # http://127.0.0.1:10940
make check
```

## Demo determinística

```text
ARA 1094 — Sanitation Lab (demo, 2026-12-17)
- Accelerated    water  100.0%  sewage  100.0%  losses   18.0%  score  96.4  gap 0.0M
- Balanced       water   98.0%  sewage   98.0%  losses   25.0%  score  93.4  gap 0.0M
- Conservative   water  92.29%  sewage  85.45%  losses  33.71%  score  84.4  gap 61.12M
best: Accelerated · estimated simulation, not an engineering study
```

## Exemplo de entrada

Veja [`exemplo/`](exemplo/) — dados fictícios e fixos (data de referência 2026-12-17), totalmente offline. Um cenário é um objeto JSON; `{"scenarios": [...]}` compara vários.

## API local

| Método | Rota | Descrição |
|---|---|---|
| GET | `/api/health` | `{"ok":true,"agente":"ara1094","porta":10940}` |
| GET | `/api/demo` | comparação demo determinística |
| POST | `/api/simular` | simula um cenário JSON |
| POST | `/api/comparar` | compara `{"scenarios":[...]}` |

## Testes

```bash
make test
make check   # testes + diff do gráfico byte a byte + demo + exemplo
```

## Privacidade

Roda só em `127.0.0.1:10940`, offline, sem telemetria, sem CDN e sem nuvem. Seus dados nunca saem da sua máquina. A interface é trilíngue (EN padrão, PT, ES) com a preferência salva em `localStorage`.

## Limites honestos

Isto é uma **simulação estimada** com premissas simplificadas e declaradas (custos unitários, 150 L/pessoa/dia, coeficiente de retorno de 80%, retorno decrescente do financiamento). **Não** substitui estudo de engenharia, plano municipal de saneamento, dados de campo nem os órgãos oficiais de água e saneamento.

## Licença

MIT © 2026 allyxzs. Veja [LICENSE](LICENSE).
