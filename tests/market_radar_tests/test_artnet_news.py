import asyncio
from market_radar.scrapers.artnet_news import ArtnetNewsScraper

async def tests_artnet_news_scraper():
    scraper = ArtnetNewsScraper()
    results = await scraper.scrape()

    assert len(results) > 0
    assert results[0].title is not None
    assert results[0].url.startswith("http")

def test_sync_runner():
    asyncio.run(tests_artnet_news_scraper())