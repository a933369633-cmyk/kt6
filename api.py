# api.py
import asyncio
import aiohttp

async def fetch_url(url: str) -> str:
    """
    Асинхронно запрашивает URL и возвращает текст ответа.
    """
    async with aiohttp.ClientSession() as session:
        async with session.get(url) as response:
            # Имитируем полезную нагрузку
            text = await response.text()
            return text

async def fetch_all(urls: list[str]) -> list[str]:
    """
    Асинхронно запрашивает несколько URL одновременно.
    """
    tasks = [fetch_url(url) for url in urls]
    return await asyncio.gather(*tasks)