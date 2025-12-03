import httpx
from abc import ABC, abstractmethod
from bs4 import BeautifulSoup
from typing import List
from market_radar.models import BaseArticle

class BaseScraper(ABC):
    def __init__(self, source_name: str):
        super().__init__()
        self.source_name = source_name
        self.client = httpx.AsyncClient(
            headers = {
                'User-Agent': 'Mozilla/5.0 (compatible; ArtAggregator/1.0)',
            },
            timeout = 30.0
        )

    async def fetch_page(self, url: str) -> str:
        """get HTML"""
        response = await self.client.get(url)
        response.raise_for_status()
        return response.text
    
    @abstractmethod
    async def scrape(self) -> List[BaseArticle]:
        pass

    async def close(self):
        await self.client.aclose()

    
