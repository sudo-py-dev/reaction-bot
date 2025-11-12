from typing import Any, Dict
from pyrogram import Client, filters
from pyrogram.errors import ReactionInvalid
from pyrogram.handlers import MessageHandler
from pyrogram.types import Message
from pyrogram.enums import MessageServiceType
from database import Chats
from random import choice
from tools.logger import logger
from tools.tools import chat_settings

emojis = (
    "❤",
    "👍",
    "👎",
    "🔥",
    "🥰",
    "👏",
    "😁",
    "🤔",
    "🤯",
    "😱",
    "🤬",
    "😢",
    "🎉",
    "🤩",
    "🤮",
    "💩",
    "🙏",
    "👌",
    "🕊",
    "🤡",
    "🥱",
    "🥴",
    "😍",
    "🐳",
    "❤️",
    "🔥",
    "🌚",
    "🌭",
    "💯",
    "🤣",
    "⚡",
    "🍌",
    "🏆",
    "💔",
    "🤨",
    "😐",
    "🍓",
    "🍾",
    "💋",
    "🖕",
    "😈",
    "😴",
    "😭",
    "🤓",
    "👻",
    "👨",
    "💻",
    "👀",
    "🎃",
    "🙈",
    "😇",
    "😨",
    "🤝",
    "✍",
    "🤗",
    "🫡",
    "🎅",
    "🎄",
    "☃",
    "💅",
    "🤪",
    "🗿",
    "🆒",
    "💘",
    "🙉",
    "🦄",
    "😘",
    "💊",
    "🙊",
    "😎",
    "👾",
    "🤷",
    "♂",
    "🤷",
    "🤷",
    "♀",
    "😡",
)


@chat_settings
async def service_message_handler(
    client: Client, message: Message, settings: Dict[str, Any]
):
    if message.service == MessageServiceType.NEW_CHAT_TITLE:
        chat_id = message.chat.id
        new_title = message.new_chat_title
        chat_type = message.chat.type.value
        Chats.update(chat_id=chat_id, chat_type=chat_type, chat_title=new_title)


@chat_settings
async def message_handler(client: Client, message: Message, settings: Dict[str, Any]):
    reactions = settings.get("reactions") or emojis
    if isinstance(reactions, str):
        reactions = [i for i in reactions if i != " "]
    react = choice(reactions)
    logger.debug("Reacting with %s", react)
    try:
        await message.react(react)
    except ReactionInvalid:
        logger.error("Invalid reaction %s", react)
    except Exception as e:
        logger.error("Failed to react: %s", e)


message_handlers = [
    MessageHandler(service_message_handler, filters.service),
    MessageHandler(message_handler, filters.text),
]
