import asyncio
from telethon import TelegramClient

# ========== CONFIG ==========
api_id = 123456          # ← Replace with your Telegram API ID
api_hash = 'your_api_hash_here'  # ← Replace with your API hash
channel_link = 'https://t.me/your_group_or_channel_link'
session_name = 'fast_sender'
# ============================

async def send_and_delete(client, chat, message_text, delay):
    """Send a message and delete it after delay seconds."""
    msg = await client.send_message(chat, message_text)
    await asyncio.sleep(delay)
    await client.delete_messages(chat, msg.id)

async def main():
    client = TelegramClient(session_name, api_id, api_hash)
    await client.start()
    print("✅ Logged in successfully!")

    # User input
    message_text = input("Enter the message to send: ")
    count = int(input("How many messages to send? "))
    rate = float(input("Messages per second (e.g. 10 or 50): "))

    interval = 1 / rate  # seconds between sends
    delete_delay = 1     # delete each msg after 1 sec

    print(f"\n🚀 Sending {count} messages to {channel_link} at {rate} msg/sec...")
    print("🕒 Each message will auto-delete 1 second after sending.\n")

    # Create client once
    tasks = []
    for i in range(count):
        tasks.append(send_and_delete(client, channel_link, message_text, delete_delay))
        await asyncio.sleep(interval)

    # Run all tasks concurrently
    await asyncio.gather(*tasks)

    print("\n✅ Done! All messages sent and deleted on schedule.")

if __name__ == "__main__":
    asyncio.run(main())
