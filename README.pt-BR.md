<p align="center"><img src="assets/demo.gif" alt="ARA 1750 demo" width="720"></p>

<p align="center"><img src="assets/logo.svg" alt="ARA 1750 logo" width="120"></p>

# ARA 1750 — Diário de Sessões de Surf

**Lembre os dias bons com exatidão — swell, vento, maré e tudo.**

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

![CI](https://github.com/allyxzs/ara1750/actions/workflows/ci.yml/badge.svg)

## O que faz

O ARA 1750 registra sessões de surf (pico, altura e período do swell, vento, maré, ondas pegas, sua nota) e pontua as condições de 0 a 100 com modelo transparente: swell no ponto ideal, período longo, vento terral e meia-maré pontuam melhor. Encontra sua melhor sessão, médias por pico, classifica dias de fraco a épico e sugere prancha para as melhores condições.

- Herói parede-da-onda com controle explorador e barras de pontuação por sessão
- Pontuação transparente 0–100: swell, período, vento, maré
- Interface trilíngue EN (padrão) / PT / ES com preferência salva
- CLI + API JSON local, demo offline determinística

## Interface

![ARA 1750](assets/print.png)

## Gráfico gerado pelo próprio código

![chart](assets/grafico.svg)

## Rodar localmente

Sem dependências externas. Só biblioteca padrão. (Python 3, standard library only)

```bash
./bin/ara1750 demo
./bin/ara1750 log exemplo/sessoes.json
./bin/ara1750 grafico assets/grafico.svg
./bin/ara1750 serve   # http://127.0.0.1:17500
make check
```

## Demo determinística

```text
ARA 1750 — Surf Session Log (demo, 2026-12-18)
2026-12-10 Praia do Farol   1.4 m/11s offshore 8 km/h mid tide · 18 waves · score 87 (epic)
2026-12-12 Praia do Farol   0.7 m/7s onshore 22 km/h high tide · 6 waves · score 36 (poor)
2026-12-14 Ponta Verde      1.9 m/13s offshore 6 km/h mid tide · 24 waves · score 96 (epic)
2026-12-15 Ponta Verde      1.1 m/9s cross 14 km/h low tide · 12 waves · score 63 (fair)
2026-12-16 Baía Serena      0.5 m/8s offshore 5 km/h mid tide · 15 waves · score 58 (fair)
2026-12-17 Baía Serena      2.6 m/12s onshore 30 km/h low tide · 4 waves · score 60 (fair)
6 sessions · 79 waves · avg score 66.7 · best 96 at Ponta Verde
best spot Ponta Verde (avg 79.5) · board for best day: shortboard · trend down
```

## Exemplo de entrada

[`exemplo/sessoes.json`](exemplo/sessoes.json) — dados fictícios e fixos (data de referência 2026-12-18), totalmente offline.

## API local

| Method | Route | Description |
|---|---|---|
| GET | `/api/health` | `{"ok":true,"agente":"ara1750","porta":17500}` |
| GET | `/api/demo` | demo determinística |
| POST | `/api/log` | analisa seu JSON |

## Testes

```bash
make test
make check   # testes + diff do gráfico byte a byte + demo + exemplo
```

## Privacidade

Roda só em `127.0.0.1`, offline, sem telemetria, sem CDN e sem nuvem. Seus dados nunca saem da sua máquina. A interface é trilíngue (EN padrão, PT, ES) com a preferência salva em `localStorage`.

## Limites honestos

Limites honestos: a pontuação é um auxílio de memória a partir dos números que você registrou — não busca previsão, boia nem tábua de marés e nada sabe dos riscos do seu pico. Confira sempre previsões oficiais e condições locais, surfe dentro da sua capacidade e nunca sozinho em água desconhecida.

## Licença

MIT © 2026 allyxzs. See [LICENSE](LICENSE).
