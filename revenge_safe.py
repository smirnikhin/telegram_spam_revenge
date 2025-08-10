from telethon import TelegramClient, events
import asyncio
import json
import os
import random

# === Настройки ===
api_id = 24472175  # свой api_id с https://my.telegram.org
api_hash = "d4fdea37c3667c6e850dc99ec8476b6f"  # свой api_hash
session_name = "revenge_session"  # имя файла сессии
emoji_message = "🤮"
messages_count = 20  # Сколько сообщений отправлять

client = TelegramClient(session_name, api_id, api_hash)

@client.on(events.NewMessage(incoming=True))
async def handler(event):
    sender = await event.get_sender()
    # Проверяем, что это не контакт
    if not sender.contact:
        print(f"🚨 Обнаружен спамер: {sender.id}. Начинаю атаку...")
        for i in range(messages_count):
            try:
                await event.respond(emoji_message)
                await asyncio.sleep(0.3)  # задержка между сообщениями
            except Exception as e:
                print(f"Ошибка при отправке {i+1}-го сообщения: {e}")
        print(f"✅ Атака на {sender.id} завершена.")
    else:
        print(f"💬 Сообщение от контакта {sender.id} пропущено.")

async def main():
    await client.start()
    print("🚀 Мститель запущен! Ждём жертв...")
    await client.run_until_disconnected()

if __name__ == "__main__":
    with client:
        client.loop.run_until_complete(main())
