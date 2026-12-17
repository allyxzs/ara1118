# ARA 1118 · Apoio de Saúde Mental

[English](README.md) · **Português** · [Español](README.es.md)

![ARA 1118 Apoio de Saúde Mental demo](assets/demo.gif)

<img src="assets/logo.svg" alt="ARA 1118 logo" width="96" align="left">

**Uma rede de apoio verde-azulada: estratégias práticas de saúde mental ordenadas para como hoje está, por regras transparentes, só na sua máquina.**

O ARA 1118 oferece apoio prático, não cuidado clínico: avalie estresse, sobrecarga, qualidade do sono, energia e apoio ao redor (0–10), diga quantos minutos tem e o que prefere, e ele ordena dez estratégias do dia a dia — respiração lenta, aterramento, caminhada curta, desacelerar para dormir, falar com alguém de confiança, escrever, um passo pequeno, natureza, limitar notícias e apoio profissional — com pontuação transparente para cada uma. Tudo roda localmente: sem conta, sem telemetria, zero dependências (só a biblioteca padrão do Python).

<br clear="left">

![Apoio de Saúde Mental](assets/print.png)

## O que faz

- **Rede de apoio como herói** — você no centro, tipos de apoio como nós ao redor, em verde-azulado e azul.
- **Cartões de estratégias ordenados** — as 6 melhores de 10, com pontuação (0–100), minutos, categoria e se cabe no seu tempo.
- **Regras transparentes** — cada pontuação é uma fórmula simples sobre suas avaliações e preferências; sem caixa-preta, sem diagnóstico.
- **Apoio profissional sempre no baralho** — e sobe na ordem quando estresse ou sobrecarga estão altos.
- **Página trilíngue** — interface completa em inglês (padrão), português e espanhol, seletor EN/PT/ES visível, preferência salva em `localStorage`.

![Pontuações das estratégias, geradas pelo agente](assets/grafico.svg)

## Exemplo real (demo determinística)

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

Rode com o seu próprio arquivo JSON (veja `exemplo/checkin.json`):

```console
$ ./bin/ara1118 support exemplo/checkin.json
$ ./bin/ara1118 support exemplo/checkin.json --json
```

A entrada é um objeto JSON: `stress`, `overwhelm`, `sleepQuality`, `energy`, `socialSupport` (cada um 0–10), `minutesAvailable` (1–120) e `preferences` opcional (qualquer de `quiet`, `movement`, `social`, `writing`, `nature`).

## Como rodar

Requer Python 3.10+. Sem instalação, sem dependências.

```console
./bin/ara1118 demo          # demo offline (registro fictício)
./bin/ara1118 serve         # http://127.0.0.1:11180/
./bin/ara1118 grafico       # assets/grafico.svg
./bin/ara1118 --version
make test
make check
```

## API local

| Rota | Descrição |
|---|---|
| `GET /` | Página trilíngue (EN/PT/ES) |
| `GET /api/health` | `{"ok":true,"agente":"ara1118","porta":11180}` |
| `GET /api/demo` | Demo fictícia determinística |
| `POST /api/support` | Corpo: objeto de registro → carga, cartões ordenados |

Entrada inválida retorna HTTP 400 com uma mensagem `error` clara.

## Testes

```console
make test
```

11 testes cobrem as regras do núcleo, validação, determinismo da demo e do gráfico, o contrato HTTP e a regra trilíngue (dicionários EN/PT/ES com o mesmo conjunto de chaves, seletor + preferência salva + inglês padrão no HTML servido e os três READMEs linkados entre si).

## Privacidade

Local e privado por desenho: o servidor escuta só em `127.0.0.1:11180`, sem CDN, sem telemetria, sem conta e sem requisição externa. O que você digita nunca sai da máquina; a única preferência guardada é o idioma da interface no `localStorage` do navegador. Notas de saúde mental são sensíveis — guarde seus arquivos onde você confia.

## Limites honestos

**Se você está em crise ou pensando em se machucar, procure ajuda profissional ou o serviço de emergência local agora mesmo.** São estratégias gerais e práticas, ordenadas por regras simples a partir das suas avaliações — **não é terapia, diagnóstico, tratamento nem avaliação de risco**. Um app não percebe como você realmente está; um profissional de saúde qualificado percebe. Se persistir ou piorar, fale com um. O registro da demo é fictício, com data de referência fixa (2026-12-17).

## Licença

MIT © 2026 allyxzs — veja [LICENSE](LICENSE).
