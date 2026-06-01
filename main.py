from telethon import TelegramClient, events
from telethon.errors import SessionPasswordNeededError
import asyncio
import random

# ====== API ======

api_id = 36272299
api_hash = "9b3ed1f6e499b1fb678b637501c609a6"

client = TelegramClient("drawn_session", api_id, api_hash)

# ====== БОТ ======

TARGET_CHAT = "@phonegetcardsbot"

# ====== РАССЫЛКА ======

SPAM_CHATS = ["@PhoneGetBoard", "@phonegettalk"]

SPAM_TEXT = """Мастерская "**DrawnUp"

Устраняю проблемы с «*разбитым экраном» и «*вздутым аккумулятором»

Цена за ремонт–**0%
Возврат при неудаче–**100%
Время ожидания *10-15 *минут
*Автоматическая *мастерская

На основе 500 отзывов будет проведён конкурс на лучший отзыв , победитель которого получит ценный приз — **артефакт. Чем больше положительных отзывов, тем выше шанс на победу


Продам фон профиля

**Редкость: Аркана (максимальная)
**Стоимость: 90кк
**Название: экран смерти
Писать в лс (торг/обмен уместен)

Для просмотра фона — посмотрите мой такк
"""

# ====== АВТО НАЖАТИЕ КНОПОК ======

@client.on(events.NewMessage(chats=TARGET_CHAT))
async def handler(event):
    try:
        msg = event.message

        if msg.buttons:
            for row in msg.buttons:
                for button in row:
                    try:
                        text = button.text.lower() if button.text else ""
                        data = button.data

                        if "принять" in text or (data and data.startswith(b"ws_ord_acc_")):
                            await msg.click(text=button.text)
                            print("📦 Принял заказ")

                        if data == b"farm_claim":
                            await msg.click(data=data)
                            print("💰 farm_claim")

                        if data == b"ws_equip_menu":
                            await msg.click(data=data)
                            print("🛠 оборудование")

                        if data == b"ws_rep_all_prop":
                            await msg.click(data=data)
                            print("🔧 починка")

                        if data == b"ws_rep_all_conf":
                            await msg.click(data=data)
                            print("✅ подтверждение")

                    except Exception as e:
                        print("❌ ошибка кнопки:", e)

    except Exception as e:
        print("❌ ошибка handler:", e)

# ====== ОСНОВНОЙ ЦИКЛ ======

async def bot_loop():
    while True:
        try:
            await client.send_message(TARGET_CHAT, "тмайнинг")
            print("⛏ тмайнинг")

            await asyncio.sleep(5)

            await client.send_message(TARGET_CHAT, "моя мастерская")
            print("🏭 мастерская")

            await asyncio.sleep(5)

        except Exception as e:
            print("❌ ошибка цикла:", e)

        await asyncio.sleep(54000)

# ====== ТКАРТОЧКА ======

async def card_loop():
    while True:
        try:
            await client.send_message(TARGET_CHAT, "ткарточка")
            print("💳 ткарточка отправлена")

        except Exception as e:
            print("❌ ошибка ткарточка:", e)

        await asyncio.sleep(7200)

# ====== ПОЧИНКА ======

async def repair_loop():
    while True:
        try:
            await client.send_message(TARGET_CHAT, "моя мастерская")
            print("🛠 авто-починка")

            await asyncio.sleep(5)

        except Exception as e:
            print("❌ ошибка починки:", e)

        await asyncio.sleep(3600)

# ====== РАССЫЛКА ======

async def spam_loop():
    while True:
        for chat in SPAM_CHATS:
            try:
                await client.send_file(
                    chat,
                    "download/photo.jpg",
                    caption=SPAM_TEXT,
                    parse_mode="md"
                )

                print(f"📢 отправлено в {chat}")
                await asyncio.sleep(10)

            except Exception as e:
                print(f"❌ ошибка рассылки {chat}:", e)
                continue  # важно — идём дальше
try:
            delay = random.randint(1260, 3600)
            print(f"⏳ ждём {delay // 60} минут")
            await asyncio.sleep(delay)

        except Exception as e:
            print("❌ ошибка задержки:", e)

# ====== MAIN ======

async def main():
    while True:  # 🔥 защита от падения всего скрипта
        try:
            print("🚀 запуск")

            await client.connect()

            if not await client.is_user_authorized():
                phone = input("Введите номер: ")

                result = await client.send_code_request(phone)
                code = input("Введите код: ")

                try:
                    await client.sign_in(
                        phone=phone,
                        code=code,
                        phone_code_hash=result.phone_code_hash
                    )
                except SessionPasswordNeededError:
                    password = input("Введите 2FA пароль: ")
                    await client.sign_in(password=password)

            print("✅ авторизация успешна")

            asyncio.create_task(bot_loop())
            asyncio.create_task(card_loop())
            asyncio.create_task(repair_loop())
            asyncio.create_task(spam_loop())

            await client.run_until_disconnected()

        except Exception as e:
            print("🔥 КРИТИЧЕСКАЯ ОШИБКА:", e)
            print("♻️ перезапуск через 10 секунд...")
            await asyncio.sleep(10)

# ====== ЗАПУСК ======

if __name__ == "__main__":
    asyncio.run(main())
