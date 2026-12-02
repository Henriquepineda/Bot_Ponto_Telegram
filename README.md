# 🤖 Bot Fiscal de Ponto - SuperBid

> "Código bom é código commitado, mas código pago é código com ponto batido!" 💸

Este projeto é um bot automatizado que envia lembretes diários no grupo do Telegram da equipe para garantir que ninguém esqueça de registrar o ponto.

## 👥 Autores

Projeto desenvolvido e mantido por:

* **[Henrique Pineda](https://github.com/Henriquepineda)**
* **[Pedro Trofino](https://github.com/litrav)**

---

## ⚙️ Como Funciona

O sistema roda 100% na nuvem usando **GitHub Actions** (Serverless), usando apenas a biblioteca padrão do Python (sem dependências externas). Não é necessário manter nenhum computador ligado.

1. O **GitHub Actions** acorda nos horários agendados (Cron Job).
2. O workflow identifica qual agendamento disparou (`github.event.schedule`) — evitando problemas em caso de atraso na fila do GitHub Actions.
3. O script envia a mensagem correspondente via API do Telegram com timeout e retentativa automática.

## ⏰ Cronograma de Disparos

Os horários estão configurados para o fuso de Brasília (BRT / UTC-3), de **Segunda a Sexta**:

| Horário (BRT) | Cron (UTC) | Tipo | Mensagem |
| :--- | :--- | :--- | :--- |
| **18h** | `53 20 * * 1-5` | `turno_18` | 🕕 *(1/3) Aviso das 18h!* Não esqueça de bater o ponto. |
| **21h** | `53 23 * * 1-5` | `turno_21` | 🕘 *(2/3) Aviso das 21h!* Não esqueça de bater o ponto. |
| **23h** | `53 1 * * 2-6` | `turno_23` | 🕚 *(3/3) Aviso das 23h!* Não esqueça de bater o ponto. |
| Manual | `workflow_dispatch` | `geral` (ou escolha) | ⚠️ *Lembrete de Ponto!* Não esqueça de conferir e bater o ponto. |

## 🚀 Como Configurar (Deploy)

Para rodar este bot no seu próprio repositório:

1. **Clone este repositório.**
2. **Crie um Bot no Telegram:**
   * Fale com o `@BotFather` e pegue o `Token`.
3. **Descubra o ID do Grupo:**
   * Adicione o bot no grupo, mande uma mensagem e pegue o Chat ID via API.
4. **Configure as Secrets no GitHub:**
   Vá em `Settings` > `Secrets and variables` > `Actions` e adicione:
   * `TELEGRAM_TOKEN`: O token do seu bot.
   * `TELEGRAM_CHAT_ID`: O ID do grupo (com o sinal de menos).

## 🛠️ Tecnologias

* [Python 3](https://www.python.org/) (biblioteca padrão `urllib`, zero dependências externas)
* [GitHub Actions](https://github.com/features/actions)
* [Telegram API](https://core.telegram.org/bots/api)

---
*Feito com ☕ e Python.*
