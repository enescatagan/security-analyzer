"""
Value objects representing search filters for security log queries.
"""

from dataclasses import dataclass
from datetime import datetime


@dataclass(slots=True)
class SearchFilters:
    """
    Encapsulate search filters for security log queries.
    """

    severity: str | None = None
    event_type: str | None = None
    date_from: datetime | None = None
    date_to: datetime | None = None

    page: int = 1
    page_size: int = 20

    sort: str = "-created_at"
