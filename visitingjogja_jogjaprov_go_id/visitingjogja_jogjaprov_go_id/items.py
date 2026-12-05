from dataclasses import dataclass


@dataclass
class Event:
    url: str
    event_name: str
    start_time: str | None
    end_time: str | None
    posted_date: str | None
    location: str | None
    fee: str | None
    text: str


@dataclass
class Navigation:
    items: list[dict]
    next_page: str | None
    subcategories: list[dict]
