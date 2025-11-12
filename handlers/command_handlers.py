import datetime
from typing import Any, Dict
from tools.enums import Messages
from tools.inline_keyboards import select_language_buttons
from pyrogram import Client
from pyrogram.types import Message
from pyrogram.enums import ChatType
from pyrogram.handlers import MessageHandler
from pyrogram import filters
from tools.logger import logger
from tools.tools import with_language, is_admin_message, chat_settings
from database import Chats
from tools.times_util import has_time_passed_since


@with_language
async def start_handler(client: Client, message: Message, language: str):
    await message.reply(Messages(language=language).start.format(client.me.full_name))


@with_language
async def help_handler(_, message: Message, language: str):
    commands = Messages(language=language).commands
    commands_str = "\n".join(
        [f"/{command} - {description}" for command, description in commands.items()]
    )
    await message.reply(Messages(language=language).help.format(commands_str))


@is_admin_message()
@with_language
async def change_language_handler(_, message: Message, language: str):
    if message.chat.type in (ChatType.GROUP, ChatType.SUPERGROUP):
        parts = message.text.split(" ")
        supported_langs = ", ".join(Messages().languages())
        if len(parts) != 2:
            error_msg = Messages(language=language).select_language_groups.format(
                supported_langs
            )
            await message.reply(error_msg)
            return
        new_lang = parts[1].strip()
        if new_lang not in Messages().languages():
            error_msg = Messages(language=language).language_not_supported.format(
                new_lang, supported_langs
            )
            await message.reply(error_msg)
            return

        await Chats.update(chat_id=message.chat.id, language=new_lang)
        messages = Messages(language=new_lang)
        await message.reply(messages.language_set_groups)
    else:
        await message.reply(
            Messages(language=language).select_language,
            reply_markup=select_language_buttons(),
        )


@is_admin_message()
@chat_settings
async def set_reactions_handler(
    client: Client, message: Message, settings: Dict[str, Any]
):
    language = settings.get("language")
    messages = Messages(language=language)
    chat_id = message.chat.id
    if has_time_passed_since(settings.get("last_reactions_update"), hours=1):
        try:
            chat_object = await client.get_chat(chat_id)
        except Exception as e:
            await message.reply(messages.something_went_wrong)
            await logger.error("Failed to get chat object %s", e)
            return
        if chat_object.available_reactions:
            available_reactions = chat_object.available_reactions
            if available_reactions.all_are_enabled or available_reactions.reactions:
                reactions = ""
                if available_reactions.reactions:
                    for reaction in available_reactions.reactions:
                        if reaction.type == "emoji":
                            reactions += reaction.emoji
                await Chats.update(
                    chat_id=chat_id,
                    last_reactions_update=datetime.datetime.now(datetime.timezone.utc),
                    reactions=reactions,
                )
                await message.reply(messages.reactions_set)
            else:
                await message.reply(messages.reactions_not_found)
        else:
            await message.reply(messages.reactions_not_found)
    else:
        await message.reply(messages.reactions_not_updated)


commands_handlers = [
    MessageHandler(start_handler, filters.command("start") & filters.private),
    MessageHandler(help_handler, filters.command("help") & filters.private),
    MessageHandler(
        change_language_handler,
        filters.command("lang") & (filters.private | filters.group),
    ),
    MessageHandler(
        set_reactions_handler,
        filters.command(["reactions", "ריגשונים"]) & filters.group,
    ),
]
