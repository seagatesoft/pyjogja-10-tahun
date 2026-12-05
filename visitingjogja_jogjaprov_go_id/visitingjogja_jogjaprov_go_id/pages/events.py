import re
from copy import deepcopy
from functools import cached_property

import extruct
from html_text import extract_text
from lxml import etree
from web_poet import WebPage, Returns, field, handle_urls

from ..dates import event_times
from ..items import Event, Navigation


@handle_urls('visitingjogja.jogjaprov.go.id')
class EventPage(WebPage, Returns[Event]):
    @cached_property
    def _title(self):
        return self.css('h1.entry-title::text').get(default='').strip()

    @cached_property
    def _structured_event(self):
        data = extruct.extract(self.response.text, syntaxes=['json-ld'])
        for entry in data.get('json-ld', []):
            for node in entry.get('@graph', [entry]):
                types = node.get('@type', [])
                if isinstance(types, str):
                    types = [types]
                if any(t == 'Event' or t.endswith('Event') for t in types):
                    return node
        return {}

    @field
    def url(self):
        return str(self.response.url)

    @field
    def event_name(self):
        name = self._structured_event.get('name')
        if name:
            return name
        # Remove only an appended parenthesized date, not years in the name.
        match = re.search(r'\s*\(([^()]*)\)\s*$', self._title)
        if match and event_times(match[1], '')[0]:
            return self._title[:match.start()].strip()
        return self._title

    @field
    def text(self):
        selected = self.css('.td-post-content')
        if not selected:
            return ''
        body = deepcopy(selected[0].root)
        for node in body.xpath('.//script | .//style | .//*[@hidden or @aria-hidden="true" or @style]'):
            hidden = node.tag in ('script', 'style') or 'hidden' in node.attrib or node.get('aria-hidden') == 'true'
            hidden = hidden or bool(re.search(r'display\s*:\s*none|visibility\s*:\s*hidden', node.get('style', ''), re.I))
            if hidden and node.getparent() is not None:
                node.getparent().remove(node)
        return extract_text(etree.tostring(body, encoding='unicode', method='html'))

    @cached_property
    def _times(self):
        return event_times(self._title, self.text)

    @field
    def start_time(self):
        return self._structured_event.get('startDate') or self._times[0]

    @field
    def end_time(self):
        return self._structured_event.get('endDate') or self._times[1]

    @field
    def posted_date(self):
        return self.css('.td-post-header time::attr(datetime), time.entry-date::attr(datetime)').get()

    @field
    def location(self):
        location = self._structured_event.get('location')
        if isinstance(location, str):
            return location
        if isinstance(location, dict):
            address = location.get('address', {})
            if isinstance(address, dict):
                address = ', '.join(str(address[k]) for k in ('streetAddress', 'addressLocality') if address.get(k))
            return ', '.join(filter(None, [location.get('name'), address])) or None
        for line in self.text.splitlines():
            match = re.search(r'(?:[📍🏛]\ufe0f?\s*(?:(?:Start\s*&\s*Finish|Lokasi|Tempat)\s*:)?|(?:^|\s)(?:Lokasi|Tempat|Venue|Start\s*&\s*Finish)\s*:)\s*(.+)', line, re.I)
            if match:
                value = match[1].strip(' .')
                district = re.search(r'\b(Gunungkidul|Gunung Kidul|Sleman|Bantul|Kulon Progo)\b', self.text)
                if district and district[0].lower() not in value.lower():
                    value += ', ' + district[0]
                return value
        for line in self.text.splitlines():
            if re.match(r'^(?:Teater|Gedung|Concert Hall|Jogja Expo Center)\s+\S', line, re.I):
                return line.strip()
        # Plain narrative venue: preserve its wording, stop at sentence boundary.
        match = re.search(r'\b(?:bertempat di|berlokasi di|digelar di|diselenggarakan di|(?:19|20)\d{2},?\s+di)\s+([^.!?\n]+)', self.text, re.I)
        return match[1].strip() if match else None

    @field
    def fee(self):
        offers = self._structured_event.get('offers')
        if isinstance(offers, dict) and offers.get('price') is not None:
            return ' '.join(str(x) for x in (offers.get('priceCurrency'), offers['price']) if x is not None)
        if self._structured_event.get('isAccessibleForFree') is True:
            return 'Gratis'
        for line in self.text.splitlines():
            free = re.search(r'\b(?:g(?:e)?ratis+|free entry|free admission)\b!*', line, re.I)
            if free:
                return free[0]
            if re.search(r'\b(?:HTM|tiket|biaya|fee|harga|registration fee)\b', line, re.I):
                # Prize amounts must never be mistaken for an admission fee.
                clause = re.split(r'(?<=[.!?])\s+', line)
                prices = [part.strip() for part in clause if re.search(r'\b(?:HTM|tiket|biaya|fee|harga)\b', part, re.I) and re.search(r'Rp\s*\.?\s*\d|IDR\s*\d|\d+\s*[kK]\b', part)]
                if prices:
                    return ' '.join(prices)
        return None


@handle_urls('visitingjogja.jogjaprov.go.id/event-agenda-pariwisata-jogja/')
class NavigationPage(WebPage, Returns[Navigation]):
    @field
    def items(self):
        result = []
        for link in self.css('.td-big-grid-post .entry-title a, .td_module_19 .entry-title a'):
            href = link.attrib.get('href')
            if href:
                result.append({'url': self.urljoin(href), 'text': ''})
        return result

    @field
    def next_page(self):
        href = self.css('.page-nav a[aria-label="next-page"]::attr(href)').get()
        return self.urljoin(href) if href else None

    @field
    def subcategories(self):
        return []
