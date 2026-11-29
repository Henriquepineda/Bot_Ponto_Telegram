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
| **18h** | `0 21 * * 1-5` | `turno_18` | 🕕 *Aviso das 18h!* Fim do expediente padrão! Se seu horário acabou, bate o ponto e até amanhã! |
| **21h** | `0 0 * * 2-6` | `turno_21` | 🕘 *Aviso das 21h!* Check-point noturno. Se continua logado, foco total ou hora de ir! |
| **23h** | `0 2 * * 2-6` | `turno_23` | 🦉 *Modo Corujão (23h)* Hora extra rolando? Não esqueça de registrar o ponto. Se já acabou, vai descansar! |
| Manual | `workflow_dispatch` | `geral` (ou escolha) | ⚠️ *Lembrete de Ponto!* Conferir registros. |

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
