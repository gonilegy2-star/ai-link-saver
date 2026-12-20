import re

from aiogram import F, Router
from aiogram.types import Message

from bot.utils.url_validator import InvalidURLError, validate_url
from bot.services.page_fetcher import FetchError, fetch_article

router = Router()

URL_PATTERN = re.compile(r"https?://\S+")


@router.message(F.text)
async def handle_text(message: Message):
    match = URL_PATTERN.search(message.text)
    if not match:
        await message.answer("Пришли мне ссылку на статью, начинающуюся с http:// или https://")
        return

    url = match.group(0)

    try:
        url = await validate_url(url)
    except InvalidURLError as error:
        await message.answer(f"Не могу принять эту ссылку: {error}")
        return

    status = await message.answer("Загружаю страницу...")

    try:
        article = await fetch_article(url)
    except FetchError as error:
        await status.edit_text(f"Не получилось: {error}")
        return

    await status.edit_text(
        f"Название: {article['title']}\n"
        f"Символов текста: {len(article['text'])}"
    )	
