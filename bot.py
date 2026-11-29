import json
import os
import sys
import time
import urllib.error
import urllib.request

MENSAGENS = {
    "turno_18": (
        "🕕 *Aviso das 18h!*\n\n"
        "🛑 Fim do expediente padrão! Se seu horário acabou, bate o ponto e até amanhã!"
    ),
    "turno_21": (
        "🕘 *Aviso das 21h!*\n\n"
        "Check-point noturno. Se continua logado, foco total ou hora de ir!"
    ),
    "turno_23": (
        "🦉 *Modo Corujão (23h)*\n\n"
        "⚠️ Hora extra rolando? Não esqueça de registrar o ponto. Se já acabou, vai descansar!"
    ),
    "geral": "⚠️ *Lembrete de Ponto!*\n\nConferir registros.",
}

MAX_TENTATIVAS = 3
TIMEOUT_SEGUNDOS = 10


def enviar_mensagem(tipo: str = "geral") -> None:
    token = os.environ.get("TELEGRAM_TOKEN", "").strip()
    chat_id = os.environ.get("TELEGRAM_CHAT_ID", "").strip()

    if not token or not chat_id:
        print(
            "Erro: variáveis de ambiente TELEGRAM_TOKEN e TELEGRAM_CHAT_ID são obrigatórias.",
            file=sys.stderr,
        )
        sys.exit(1)

    msg = MENSAGENS.get(tipo, MENSAGENS["geral"])
    url = f"https://api.telegram.org/bot{token}/sendMessage"
    body = json.dumps(
        {"chat_id": chat_id, "text": msg, "parse_mode": "Markdown"}
    ).encode("utf-8")

    request = urllib.request.Request(
        url,
        data=body,
        headers={"Content-Type": "application/json"},
        method="POST",
    )

    for tentativa in range(1, MAX_TENTATIVAS + 1):
        try:
            with urllib.request.urlopen(request, timeout=TIMEOUT_SEGUNDOS) as response:
                data = json.loads(response.read().decode("utf-8"))
                if data.get("ok"):
                    print(f"Mensagem '{tipo}' enviada com sucesso.")
                    return
                print(
                    f"Erro na API do Telegram: {data.get('description', 'resposta inválida')}",
                    file=sys.stderr,
                )
                sys.exit(1)
        except urllib.error.HTTPError as err:
            retentavel = err.code == 429 or err.code >= 500
            print(
                f"Erro HTTP {err.code} ao enviar mensagem (tentativa {tentativa}/{MAX_TENTATIVAS}).",
                file=sys.stderr,
            )
            if not retentavel or tentativa == MAX_TENTATIVAS:
                sys.exit(1)
            retry_after = err.headers.get("Retry-After")
            espera = int(retry_after) if retry_after and retry_after.isdigit() else 2 ** (tentativa - 1)
            time.sleep(espera)
        except urllib.error.URLError as err:
            print(
                f"Erro de rede ao enviar mensagem (tentativa {tentativa}/{MAX_TENTATIVAS}): {err.reason}",
                file=sys.stderr,
            )
            if tentativa == MAX_TENTATIVAS:
                sys.exit(1)
            time.sleep(2 ** (tentativa - 1))


if __name__ == "__main__":
    tipo_arg = sys.argv[1] if len(sys.argv) > 1 else "geral"
    enviar_mensagem(tipo_arg)
