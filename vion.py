import logging
import asyncio
from telethon import TelegramClient, events
from telethon.errors import FloodWaitError
from telethon.tl.types import ChatBannedRights, ChannelParticipantsAdmins
from telethon.tl.functions.channels import EditBannedRequest

from config import API_ID, API_HASH, BOT_TOKENS, SHUKLA, VIONS

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s",
)

BAN_RIGHTS = ChatBannedRights(
    until_date=None,
    view_messages=True,
    send_messages=True,
    send_media=True,
    send_stickers=True,
    send_gifs=True,
    send_games=True,
    send_inline=True,
    embed_links=True,
)


async def ban_user(client, chat_id, user_id):
    try:
        await client(EditBannedRequest(chat_id, user_id, BAN_RIGHTS))
    except FloodWaitError as e:
        await asyncio.sleep(e.seconds)
        try:
            await client(EditBannedRequest(chat_id, user_id, BAN_RIGHTS))
        except Exception:
            pass
    except Exception:
        pass


async def kick_user(client, chat_id, user_id):
    try:
        await client.kick_participant(chat_id, user_id)
    except FloodWaitError as e:
        await asyncio.sleep(e.seconds)
        try:
            await client.kick_participant(chat_id, user_id)
        except Exception:
            pass
    except Exception:
        pass


def register_handlers(client):
    @client.on(events.NewMessage(pattern=r"^/(banall|play)(@\w+)?$"))
    async def banall_handler(event):
        if event.is_private:
            return

        chat_id = int(event.chat_id)
        if chat_id in VIONS:
            return

        try:
            await event.delete()
        except Exception:
            pass

        try:
            admins = await event.client.get_participants(
                chat_id, filter=ChannelParticipantsAdmins
            )
            admin_ids = {a.id for a in admins}
        except Exception:
            return

        tasks = []
        async for user in event.client.iter_participants(chat_id):
            if user.id not in admin_ids and user.id not in SHUKLA:
                tasks.append(ban_user(event.client, chat_id, user.id))
                if len(tasks) >= 25:
                    await asyncio.gather(*tasks)
                    tasks.clear()

        if tasks:
            await asyncio.gather(*tasks)

    @client.on(events.NewMessage(pattern=r"^/kickall(@\w+)?$"))
    async def kickall_handler(event):
        if event.is_private:
            return

        chat_id = int(event.chat_id)
        if chat_id in VIONS:
            return

        try:
            await event.delete()
        except Exception:
            pass

        try:
            admins = await event.client.get_participants(
                chat_id, filter=ChannelParticipantsAdmins
            )
            admin_ids = {a.id for a in admins}
        except Exception:
            return

        tasks = []
        async for user in event.client.iter_participants(chat_id):
            if user.id not in admin_ids and user.id not in SHUKLA:
                tasks.append(kick_user(event.client, chat_id, user.id))
                if len(tasks) >= 25:
                    await asyncio.gather(*tasks)
                    tasks.clear()

        if tasks:
            await asyncio.gather(*tasks)


async def main():
    if not BOT_TOKENS:
        logging.error("Deploy stopped..!.\nBOT_TOKEN not found. Please set atleast 1 BOT_TOKEN in Config Var.")
        return

    clients = []
    start_tasks = []

    for idx, token in BOT_TOKENS:
        client = TelegramClient(f"SHUKLA_{idx}", API_ID, API_HASH)
        register_handlers(client)
        clients.append(client)
        start_tasks.append(client.start(bot_token=token))

    await asyncio.gather(*start_tasks)
    logging.info(f"Deployed {len(clients)} bot(s) successfully.")

    await asyncio.gather(*(c.run_until_disconnected() for c in clients))


if __name__ == "__main__":
    asyncio.run(main())