import scrapy
from dataclasses import replace
from scrapy_poet import DummyResponse

from ..items import Event, Navigation


class EventsSpider(scrapy.Spider):
    name = 'events'
    allowed_domains = ['visitingjogja.jogjaprov.go.id']
    start_urls = ['https://visitingjogja.jogjaprov.go.id/event-agenda-pariwisata-jogja/']

    def parse_event(self, response: scrapy.http.Response, event: Event):
        original_url = (response.meta.get('redirect_urls') or [response.request.url])[0]
        yield replace(event, url=original_url)

    async def parse(self, response: DummyResponse, nav: Navigation):
        for item in nav.items:
            yield scrapy.Request(item['url'], callback=self.parse_event)
        if nav.next_page:
            yield scrapy.Request(nav.next_page, callback=self.parse)
