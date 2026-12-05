from scrapy import Request
from scrapy.http import HtmlResponse

from visitingjogja_jogjaprov_go_id.items import Event
from visitingjogja_jogjaprov_go_id.spiders.events import EventsSpider


def test_preserves_original_url_after_redirect():
    original = 'https://visitingjogja.jogjaprov.go.id/123/original/'
    final = 'https://visitingjogja.jogjaprov.go.id/123/renamed/'
    request = Request(final, meta={'redirect_urls': [original]})
    response = HtmlResponse(final, request=request)
    event = Event(final, 'Event', None, None, None, None, None, 'Body')
    result, = EventsSpider().parse_event(response, event)
    assert result.url == original
    assert event.url == final
