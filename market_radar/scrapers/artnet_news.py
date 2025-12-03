from datetime import datetime
from typing import List
import feedparser
import asyncio
from market_radar.models import MarketNewsfeed
from market_radar.scrapers.base import BaseScraper

class ArtnetNewsScraper(BaseScraper):
    RSS_URL = "https://news.artnet.com/feed"

    def __init__(self):
        super().__init__(source_name="Artnet News")

    async def scrape(self) -> List[MarketNewsfeed]:
        feed = feedparser.parse(self.RSS_URL)
        articles = []
        for entry in feed.entries[:10]:
            article = MarketNewsfeed(
                id=f"artnet_{entry.id}",
                source=self.source_name,
                title=entry.title,
                date=datetime(*entry.published_parsed[:6]),
                url=entry.link,
                summary=entry.get('summary', ''),
                tags=[tag.term for tag in entry.get('tags', [])]
            )
            articles.append(article)
        return articles
    
if __name__ == "__main__":
    async def main():
        scraper = ArtnetNewsScraper()
        results = await scraper.scrape()
        print(f"Collected news: {len(results)}\n")
        for a in results:
            print(a) 
            # print(a.model_dump_json(indent=2)) 

    asyncio.run(main())