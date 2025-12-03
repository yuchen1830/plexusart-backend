from pydantic import BaseModel, HttpUrl
from datetime import datetime
from typing import Optional, List
from enum import Enum

class SourceCategory(str, Enum):
    # { id: 'all', label: 'All Updates', icon: TrendingUp },
    # { id: 'newsfeed', label: 'Market Newsfeed', icon: MessageCircle },
    # { id: 'auctions', label: 'Auction Results', icon: Database },
    # { id: 'institutional', label: 'Institutional Watch', icon: Building2 },
    # { id: 'social', label: 'Social Pulse', icon: Eye }
    NEWS = "newsfeed"
    AUCTIONS = "auctions"
    INSTITUTIONAL = "institutional"
    SOCIAL = "social"

class BaseArticle(BaseModel):
    id: str
    source: str
    title: str
    category: SourceCategory
    date: datetime
    url: HttpUrl
    raw_html: Optional[str] = None

class MarketNewsfeed(BaseArticle):
    category: SourceCategory = SourceCategory.NEWS
    summary: Optional[str] = None
    tags: List[str] = []

class AuctionResults(BaseArticle):
    category: SourceCategory=SourceCategory.AUCTIONS
    artist: str
    hammer_price: Optional[float] = None
    estimate_low: Optional[float] = None
    estimate_high: Optional[float] = None
    lot_number: Optional[str] = None

class InstitutionalWatch(BaseArticle):
    category: SourceCategory=SourceCategory.INSTITUTIONAL
    location: str
    exhibition_type: str
    artist: List[str] = []
    start_date: Optional[datetime] = None
    end_data: Optional[datetime] = None


