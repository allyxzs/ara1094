<p align="center"><img src="assets/demo.gif" alt="ARA 1094 demo" width="720"></p>

<p align="center"><img src="assets/logo.svg" alt="ARA 1094 logo" width="120"></p>

# ARA 1094 — Laboratorio de Saneamiento

**Mueve tres controles — inversión, cobertura, pérdidas — y mira cómo responden los indicadores estimados de saneamiento, solo en tu máquina.**

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

![CI](https://github.com/allyxzs/ara1094/actions/workflows/ci.yml/badge.svg)

## Qué hace

ARA 1094 simula escenarios y experimentos de saneamiento: desde un punto de partida (población, cobertura actual de agua/alcantarillado, pérdidas, tratamiento) y tres palancas (inversión por año, meta de cobertura, meta de pérdidas en un horizonte), estima cobertura final, pérdidas, falta de fondos, personas aún sin servicio, agua ahorrada al recortar pérdidas, alcantarillado recolectado, carga de DBO removida, costo por persona recién atendida y una nota de 0–100, además de la proyección año a año. Los escenarios se pueden comparar y clasificar.

- Controles héroe (inversión, meta de cobertura, meta de pérdidas) con indicadores estimados en vivo y escenarios listos
- Modelo transparente: cada supuesto de costo/caudal es una constante nombrada en el código
- Interfaz trilingüe EN (predeterminado) / PT / ES con preferencia guardada
- CLI + API JSON local, demo determinista sin conexión

## Interfaz

![ARA 1094](assets/print.png)

## Gráfico generado por el propio código

![grafico](assets/grafico.svg)

## Cómo ejecutar

Sin dependencias externas. (Python 3, solo biblioteca estándar)

```bash
./bin/ara1094 demo
./bin/ara1094 simular exemplo/cenario.json
./bin/ara1094 grafico assets/grafico.svg
./bin/ara1094 serve   # http://127.0.0.1:10940
make check
```

## Demo determinista

```text
ARA 1094 — Sanitation Lab (demo, 2026-12-17)
- Accelerated    water  100.0%  sewage  100.0%  losses   18.0%  score  96.4  gap 0.0M
- Balanced       water   98.0%  sewage   98.0%  losses   25.0%  score  93.4  gap 0.0M
- Conservative   water  92.29%  sewage  85.45%  losses  33.71%  score  84.4  gap 61.12M
best: Accelerated · estimated simulation, not an engineering study
```

## Ejemplo de entrada

Mira [`exemplo/`](exemplo/) — datos ficticios y fijos (fecha de referencia 2026-12-17), totalmente sin conexión. Un escenario es un objeto JSON; `{"scenarios": [...]}` compara varios.

## API local

| Método | Ruta | Descripción |
|---|---|---|
| GET | `/api/health` | `{"ok":true,"agente":"ara1094","porta":10940}` |
| GET | `/api/demo` | comparación demo determinista |
| POST | `/api/simular` | simula un escenario JSON |
| POST | `/api/comparar` | compara `{"scenarios":[...]}` |

## Pruebas

```bash
make test
make check   # pruebas + diff del gráfico byte a byte + demo + ejemplo
```

## Privacidad

Funciona solo en `127.0.0.1:10940`, sin conexión, sin telemetría, sin CDN y sin nube. Tus datos nunca salen de tu máquina. La interfaz es trilingüe (EN predeterminado, PT, ES) con la preferencia guardada en `localStorage`.

## Límites honestos

Esto es una **simulación estimada** con supuestos simplificados y declarados (costos unitarios, 150 L/persona/día, coeficiente de retorno del 80%, rendimiento decreciente de la financiación). **No** sustituye un estudio de ingeniería, un plan municipal de saneamiento, datos de campo ni los organismos oficiales de agua y saneamiento.

## Licencia

MIT © 2026 allyxzs. Mira [LICENSE](LICENSE).
