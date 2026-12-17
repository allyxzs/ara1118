# ARA 1118 · Apoyo de Salud Mental

[English](README.md) · [Português](README.pt-BR.md) · **Español**

![ARA 1118 Apoyo de Salud Mental demo](assets/demo.gif)

<img src="assets/logo.svg" alt="ARA 1118 logo" width="96" align="left">

**Una red de apoyo verde azulada: estrategias prácticas de salud mental ordenadas según cómo se siente hoy, por reglas transparentes, solo en tu máquina.**

ARA 1118 ofrece apoyo práctico, no atención clínica: valora estrés, agobio, calidad del sueño, energía y apoyo a tu alrededor (0–10), di cuántos minutos tienes y qué prefieres, y ordena diez estrategias cotidianas — respiración lenta, anclaje, caminata corta, desacelerar para dormir, hablar con alguien de confianza, escribir, un paso pequeño, naturaleza, limitar noticias y apoyo profesional — con una puntuación transparente para cada una. Todo funciona localmente: sin cuenta, sin telemetría, cero dependencias (solo la biblioteca estándar de Python).

<br clear="left">

![Apoyo de Salud Mental](assets/print.png)

## Qué hace

- **Red de apoyo como héroe** — tú en el centro, tipos de apoyo como nodos alrededor, en verde azulado y azul.
- **Tarjetas de estrategias ordenadas** — las 6 mejores de 10, con puntuación (0–100), minutos, categoría y si cabe en tu tiempo.
- **Reglas transparentes** — cada puntuación es una fórmula simple sobre tus valoraciones y preferencias; sin caja negra, sin diagnóstico.
- **El apoyo profesional siempre está en la baraja** — y sube en el orden cuando el estrés o el agobio son altos.
- **Página trilingüe** — interfaz completa en inglés (por defecto), portugués y español, selector EN/PT/ES visible, preferencia guardada en `localStorage`.

![Puntuaciones de estrategias, generadas por el agente](assets/grafico.svg)

## Ejemplo real (demo determinista)

```console
$ ./bin/ara1118 demo
ARA 1118 Mental Health Support — demo (fictional check-in) (2026-12-17)
Stress 7 · Overwhelm 6 · Sleep quality 4 · Energy 4 · Support 5 · 20 min available
Load today: 61.5/100 (heavy)
Strategy cards:
   86  breathing         5 min  calm      fits
   69  grounding         5 min  calm      fits
   62  professional     30 min  support   longer than your time
   60  sleep_winddown   20 min  rest      fits
   58  walk             15 min  movement  fits
   49  small_steps      10 min  routine   fits
Practical support only — not therapy, diagnosis or treatment. In crisis, seek professional help or local emergency services.
```

Ejecútalo con tu propio archivo JSON (ver `exemplo/checkin.json`):

```console
$ ./bin/ara1118 support exemplo/checkin.json
$ ./bin/ara1118 support exemplo/checkin.json --json
```

La entrada es un objeto JSON: `stress`, `overwhelm`, `sleepQuality`, `energy`, `socialSupport` (cada uno 0–10), `minutesAvailable` (1–120) y `preferences` opcional (cualquiera de `quiet`, `movement`, `social`, `writing`, `nature`).

## Cómo ejecutarlo

Requiere Python 3.10+. Sin instalación, sin dependencias.

```console
./bin/ara1118 demo          # demo sin conexión (registro ficticio)
./bin/ara1118 serve         # http://127.0.0.1:11180/
./bin/ara1118 grafico       # assets/grafico.svg
./bin/ara1118 --version
make test
make check
```

## API local

| Ruta | Descripción |
|---|---|
| `GET /` | Página trilingüe (EN/PT/ES) |
| `GET /api/health` | `{"ok":true,"agente":"ara1118","porta":11180}` |
| `GET /api/demo` | Demo ficticia determinista |
| `POST /api/support` | Cuerpo: objeto de registro → carga, tarjetas ordenadas |

Una entrada inválida devuelve HTTP 400 con un mensaje `error` claro.

## Pruebas

```console
make test
```

11 pruebas cubren las reglas del núcleo, la validación, el determinismo de la demo y del gráfico, el contrato HTTP y la regla trilingüe (diccionarios EN/PT/ES con el mismo conjunto de claves, selector + preferencia guardada + inglés por defecto en el HTML servido y los tres README enlazados entre sí).

## Privacidad

Local y privado por diseño: el servidor escucha solo en `127.0.0.1:11180`, sin CDN, sin telemetría, sin cuenta y sin peticiones externas. Lo que escribes nunca sale de la máquina; la única preferencia guardada es el idioma de la interfaz en el `localStorage` del navegador. Las notas de salud mental son sensibles: guarda tus archivos donde confíes.

## Límites honestos

**Si estás en crisis o pensando en hacerte daño, busca ayuda profesional o los servicios de emergencia locales ahora mismo.** Son estrategias generales y prácticas, ordenadas por reglas simples desde tus valoraciones: **no es terapia, diagnóstico, tratamiento ni evaluación de riesgo**. Una app no nota cómo estás realmente; un profesional de salud calificado sí. Si persiste o empeora, habla con uno. El registro de la demo es ficticio, con fecha de referencia fija (2026-12-17).

## Licencia

MIT © 2026 allyxzs — ver [LICENSE](LICENSE).
