<p align="center"><img src="assets/demo.gif" alt="ARA 1750 demo" width="720"></p>

<p align="center"><img src="assets/logo.svg" alt="ARA 1750 logo" width="120"></p>

# ARA 1750 — Diario de Sesiones de Surf

**Recuerda los días buenos con exactitud — swell, viento, marea y todo.**

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

![CI](https://github.com/allyxzs/ara1750/actions/workflows/ci.yml/badge.svg)

## Qué hace

ARA 1750 registra sesiones de surf (pico, altura y período del swell, viento, marea, olas cogidas, tu nota) y puntúa las condiciones de 0 a 100 con un modelo transparente: swell en el punto ideal, período largo, viento terral y media marea puntúan mejor. Encuentra tu mejor sesión, promedios por pico, clasifica días de flojo a épico y sugiere tabla para las mejores condiciones.

- Héroe pared-de-la-ola con control explorador y barras de puntuación por sesión
- Puntuación transparente 0–100: swell, período, viento, marea
- Interfaz trilingüe EN (por defecto) / PT / ES con preferencia guardada
- CLI + API JSON local, demo determinista sin conexión

## Interfaz

![ARA 1750](assets/print.png)

## Gráfico generado por el propio código

![chart](assets/grafico.svg)

## Ejecutar localmente

Sin dependencias externas. Solo biblioteca estándar. (Python 3, standard library only)

```bash
./bin/ara1750 demo
./bin/ara1750 log exemplo/sessoes.json
./bin/ara1750 grafico assets/grafico.svg
./bin/ara1750 serve   # http://127.0.0.1:17500
make check
```

## Demo determinista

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

## Ejemplo de entrada

[`exemplo/sessoes.json`](exemplo/sessoes.json) — datos ficticios y fijos (fecha de referencia 2026-12-18), totalmente sin conexión.

## API local

| Method | Route | Description |
|---|---|---|
| GET | `/api/health` | `{"ok":true,"agente":"ara1750","porta":17500}` |
| GET | `/api/demo` | demo determinista |
| POST | `/api/log` | analiza tu JSON |

## Pruebas

```bash
make test
make check   # pruebas + diff del gráfico byte a byte + demo + ejemplo
```

## Privacidad

Corre solo en `127.0.0.1`, sin conexión, sin telemetría, sin CDN y sin nube. Tus datos nunca salen de tu máquina. La interfaz es trilingüe (EN por defecto, PT, ES) con la preferencia guardada en `localStorage`.

## Límites honestos

Límites honestos: la puntuación es una ayuda de memoria a partir de los números que registraste; no busca pronóstico, boya ni tabla de mareas y no conoce los peligros de tu pico. Revisa siempre pronósticos oficiales y condiciones locales, surfea dentro de tu capacidad y nunca solo en aguas desconocidas.

## Licencia

MIT © 2026 allyxzs. See [LICENSE](LICENSE).
