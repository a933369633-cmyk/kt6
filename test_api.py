# test_api.py
import pytest
from unittest.mock import patch
from api import fetch_url, fetch_all

pytestmark = pytest.mark.asyncio

# Создаем фейковые классы для имитации aiohttp
class MockResponse:
    def __init__(self, text):
        self._text = text

    async def text(self):
        return self._text

    async def __aenter__(self):
        return self

    async def __aexit__(self, exc_type, exc_val, exc_tb):
        pass

class MockSession:
    def __init__(self, *args, **kwargs):
        self._url = ""

    def get(self, url):
        self._url = url
        # Возвращаем фейковый ответ с текстом
        return MockResponse(f"Mocked response for {url}")

    async def __aenter__(self):
        return self

    async def __aexit__(self, exc_type, exc_val, exc_tb):
        pass


# Тест 1: Проверка одиночного запроса (подменяем сессию на наш фейк)
@patch('api.aiohttp.ClientSession', new=MockSession)
async def test_fetch_url_success():
    result = await fetch_url("http://example.com")
    assert result == "Mocked response for http://example.com"

# Тест 2: Проверка множественного запроса (оставляем без изменений, он работал)
@patch('api.fetch_url')
async def test_fetch_all_success(mock_fetch_url):
    async def mock_fetch(url):
        return f"Data from {url}"
    
    mock_fetch_url.side_effect = mock_fetch
    
    urls = ["http://site1.com", "http://site2.com", "http://site3.com"]
    results = await fetch_all(urls)
    
    assert len(results) == 3
    assert results[0] == "Data from http://site1.com"
    assert results[1] == "Data from http://site2.com"
    assert results[2] == "Data from http://site3.com"
    assert mock_fetch_url.call_count == 3