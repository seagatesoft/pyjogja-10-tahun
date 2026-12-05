# Visiting Jogja events

Scrapy crawler with web-poet page objects for the Event / Agenda Pariwisata
Jogja category. Run commands from this directory:

```sh
uv sync
uv run scrapy crawl events -O events.jsonl
```

The full crawl follows category pagination. Scrapy deduplicates repeated featured
article URLs. Requests run one at a time with a one-second delay and respect
robots.txt. No API keys or browser rendering are required.

For a bounded preview:

```sh
uv run scrapy crawl events -s CLOSESPIDER_ITEMCOUNT=8 -s CLOSESPIDER_PAGECOUNT=15 -O preview.jsonl
```

Records contain exactly `url`, `event_name`, `start_time`, `end_time`,
`posted_date`, `location`, `fee`, and `text`. Dates use ISO 8601; date-only
information stays date-only. Clock times carry an offset only when the source
specifies a timezone. Missing data is `null`. The text contains the article body
without HTML or hidden widgets. Original article URLs are preserved without
canonical rewriting.

Extraction first uses structured Event data when available, then conservative
rules for Indonesian dates and labelled venues, hours, and fees in the article.
Dates for registration, ticket sales, and gate opening are kept separate from
event dates and times.
Fees retain the source wording, including package distinctions. Article calendars
are retained as source articles; they are not expanded into events from posters.
Information present only inside images is not extracted. Unrecognised prose may
need additional extraction rules; the complete text is retained for review.

Regression checks use captured HTML (no network requests):

```sh
uv run --with pytest python -m pytest fixtures/ tests/
```

Fixtures cover recent and older layouts, date ranges, explicit hours, free and
paid events, ticket-sale times, featured links, pagination, and the final page.
`sample-events.jsonl` contains the bounded validation crawl, not the full archive.
