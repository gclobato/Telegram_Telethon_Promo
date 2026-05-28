import asyncio
import os
from dotenv import load_dotenv
from telethon import TelegramClient, events

load_dotenv()

API_ID       = int(os.getenv("API_ID"))
API_HASH     = os.getenv("API_HASH")
BOT_TOKEN    = os.getenv("BOT_TOKEN")
MEU_CHAT_ID  = int(os.getenv("MEU_CHAT_ID"))

# IDs ou usernames dos grupos que quer monitorar
GRUPOS_MONITORADOS = [
    "username_do_grupo",   # ex: "promoçõesbrasil"
    -1001234567890,        # ou pelo ID numérico
]

# Produtos que quer monitorar (case-insensitive)
PRODUTOS = [
    "",
    "iphone",
    "tênis nike",
    # adicione quantos quiser
]
s
client = TelegramClient("sessao_monitor", API_ID, API_HASH)

@client.on(events.NewMessage(chats=GRUPOS_MONITORADOS))
async def handler(event):
    texto = event.message.text or ""
    texto_lower = texto.lower()

    for produto in PRODUTOS:
        if produto.lower() in texto_lower:
            link = f"https://t.me/c/{str(event.chat_id)[4:]}/{event.id}"
            mensagem = (
                f"🔔 *Produto encontrado: {produto.upper()}*\n\n"
                f"📢 Grupo: `{event.chat.title}`\n"
                f"💬 Mensagem:\n{texto[:300]}\n\n"
                f"🔗 [Ver no Telegram]({link})"
            )
            await client.send_message(
                MEU_CHAT_ID,
                mensagem,
                parse_mode="markdown",
                link_preview=False
            )
            print(f"✅ Notificado: {produto} | {event.chat.title}")
            break  # Evita notificar múltiplos produtos da mesma msg

async def main():
    print(" Monitor iniciado...")
    await client.start()
    print(" Conectado! Monitorando grupos...")
    await client.run_until_disconnected()

if __name__ == "__main__":
    asyncio.run(main())