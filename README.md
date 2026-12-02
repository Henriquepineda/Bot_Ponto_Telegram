# 🤖 Bot Fiscal de Ponto - SuperBid

> "Código bom é código commitado, mas código pago é código com ponto batido!" 💸

Este projeto é um bot automatizado que envia lembretes diários no grupo do Telegram da equipe para garantir que ninguém esqueça de registrar o ponto.

## 👥 Autores

Projeto desenvolvido e mantido por:

* **[Henrique Pineda](https://github.com/Henriquepineda)**
* **[Pedro Trofino](https://github.com/litrav)**

---

## ⚙️ Como Funciona

O sistema roda 100% na nuvem usando **GitHub Actions** acionado no horário exato via API (`workflow_dispatch`) pelo **cron-job.org**, utilizando apenas a biblioteca padrão do Python (sem dependências externas). Não é necessário manter nenhum computador ligado.

1. O **cron-job.org** dispara um `POST` para a API do GitHub Actions exatamente às **18h, 21h e 23h** (Seg–Sex, fuso `America/Sao_Paulo`).
2. O **GitHub Actions** executa o workflow `lembrete-ponto.yml` em ~10 segundos.
3. O script `bot.py` envia a mensagem correspondente via API do Telegram com timeout e retentativa automática.

## ⏰ Cronograma de Disparos

Horário de Brasília (`America/Sao_Paulo`), de **Segunda a Sexta**:

| Horário (BRT) | Input `tipo` | Mensagem |
| :--- | :--- | :--- |
| **18h** | `turno_18` | 🕕 *(1/3) Aviso das 18h!* Não esqueça de bater o ponto. |
| **21h** | `turno_21` | 🕘 *(2/3) Aviso das 21h!* Não esqueça de bater o ponto. |
| **23h** | `turno_23` | 🕚 *(3/3) Aviso das 23h!* Não esqueça de bater o ponto. |
| Manual | `geral` | ⚠️ *Lembrete de Ponto!* Não esqueça de conferir e bater o ponto. |
| Dry-run | `teste` | Valida o disparo sem enviar mensagem ao Telegram. |

## 🚀 Como Configurar (Deploy)

1. **Crie um Bot no Telegram** com o `@BotFather` e obtenha o `Token` e o `Chat ID` do grupo.
2. **Configure as Secrets no GitHub** (`Settings` > `Secrets and variables` > `Actions`):
   * `TELEGRAM_TOKEN`: token do bot.
   * `TELEGRAM_CHAT_ID`: ID do grupo (com o sinal de menos).
3. **Crie um Fine-grained Personal Access Token no GitHub** (`Settings` > `Developer settings` > `Personal access tokens` > `Fine-grained tokens`):
   * **Repository access:** `Bot_Ponto_Telegram`
   * **Repository permissions:** `Actions` → **Read and write**
4. **Configure 3 cronjobs no [cron-job.org](https://cron-job.org)** (Seg–Sex às `18:00`, `21:00` e `23:00`, fuso `America/Sao_Paulo`):
   * **URL:** `https://api.github.com/repos/Henriquepineda/Bot_Ponto_Telegram/actions/workflows/lembrete-ponto.yml/dispatches`
   * **Method:** `POST`
   * **Headers:**
     * `Authorization: Bearer SEU_TOKEN`
     * `Accept: application/vnd.github+json`
     * `Content-Type: application/json`
   * **Body:**
     * 18h: `{"ref":"main","inputs":{"tipo":"turno_18"}}`
     * 21h: `{"ref":"main","inputs":{"tipo":"turno_21"}}`
     * 23h: `{"ref":"main","inputs":{"tipo":"turno_23"}}`

## 🛠️ Tecnologias

* [Python 3](https://www.python.org/) (biblioteca padrão `urllib`, zero dependências externas)
* [GitHub Actions](https://github.com/features/actions)
* [cron-job.org](https://cron-job.org)
* [Telegram API](https://core.telegram.org/bots/api)

---
*Feito com ☕ e Python.*
