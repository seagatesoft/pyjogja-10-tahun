"""Conservative parsing of Indonesian event dates; never supply today's date."""

import re
from datetime import date

MONTHS = {
    'januari': 1, 'january': 1, 'jan': 1,
    'februari': 2, 'february': 2, 'feb': 2,
    'maret': 3, 'march': 3, 'mar': 3,
    'april': 4, 'apr': 4, 'mei': 5, 'may': 5,
    'juni': 6, 'june': 6, 'jun': 6,
    'juli': 7, 'july': 7, 'jul': 7,
    'agustus': 8, 'august': 8, 'agu': 8, 'agt': 8, 'aug': 8,
    'september': 9, 'sep': 9, 'sept': 9,
    'oktober': 10, 'october': 10, 'okt': 10, 'oct': 10,
    'november': 11, 'nov': 11,
    'desember': 12, 'december': 12, 'des': 12, 'dec': 12,
}
MONTH = '(?:' + '|'.join(sorted(MONTHS, key=len, reverse=True)) + ')'
SEP = r'\s*(?:-|–|—|s\.?\s*/\s*d\.?|sampai|hingga|sampai dengan|to)\s*(?:tanggal\s*)?'
DATE = re.compile(
    rf'(?<!\d)(?P<d1>\d{{1,2}})\s*(?P<m1>{MONTH})?'
    rf'(?:\s*(?P<y1>20\d{{2}}|19\d{{2}}))?'
    rf'(?:{SEP}(?P<d2>\d{{1,2}})\s*(?P<m2>{MONTH})?)?'
    rf'\s+(?P<year>20\d{{2}}|19\d{{2}})\b', re.I,
)
CLOCK = re.compile(r'(?<![\d.,])([01]?\d|2[0-3])[:.]([0-5]\d)(?!\d)')


def date_range(value: str, year: int | None = None) -> tuple[str | None, str | None]:
    match = DATE.search(value)
    if not match and year:
        # Year inference is allowed only from the article's explicit event title.
        match = DATE.search(f'{value.strip()} {year}')
    if not match:
        return None, None
    g = match.groupdict()
    first_month = g['m1'] or g['m2']
    if not first_month:
        return None, None
    try:
        end_year = int(g['year'])
        start_year = int(g['y1'] or g['year'])
        month = MONTHS[first_month.lower()]
        end_month = MONTHS[(g['m2'] or first_month).lower()]
        if g['d2'] and not g['y1'] and month > end_month:
            start_year -= 1
        start = date(start_year, month, int(g['d1'])).isoformat()
        end = date(end_year, end_month, int(g['d2'])).isoformat() if g['d2'] else None
    except ValueError:
        return None, None
    return start, end


def event_times(title: str, text: str) -> tuple[str | None, str | None]:
    start, end = date_range(title)
    year_match = re.search(r'\b(20\d{2}|19\d{2})\b', title)
    year = int(year_match[1]) if year_match else None
    lines = text.splitlines()
    if not start:
        # Prefer explicitly labelled schedules over incidental narrative dates.
        candidates = sorted(lines, key=lambda line: not bool(
            re.search(r'📅|tanggal|diselenggarakan|dilaksanakan|berlangsung', line, re.I)))
        for line in candidates:
            if re.search(r'pendaftaran|registrasi|register|early bird|deadline|hadiah', line, re.I):
                continue
            start, end = date_range(line, year)
            if start:
                break
    if not start:
        return None, None
    for index, line in enumerate(lines):
        if not re.search(r'\bwaktu\b|\bpukul\b|\bjam\b|\bWIB\b|\bWITA\b|\bWIT\b|🕐|⏰', line, re.I):
            continue
        context = '\n'.join(lines[max(0, index - 1):index + 1])
        if re.search(r'pendaftaran|registrasi|reservasi|deadline|(?:open|close)\s+gate|war tiket|beli tiket|tiket.*(?:dipesan|dibuka|mulai)', context, re.I):
            continue
        clocks = CLOCK.findall(line)
        if not clocks:
            continue
        zone = re.search(r'\b(WIB|WITA|WIT)\b', line, re.I)
        suffix = {'WIB': '+07:00', 'WITA': '+08:00', 'WIT': '+09:00'}.get(
            zone[1].upper(), '') if zone else ''
        start += f'T{int(clocks[0][0]):02}:{clocks[0][1]}:00{suffix}'
        if len(clocks) > 1:
            end = (end or start[:10]) + f'T{int(clocks[1][0]):02}:{clocks[1][1]}:00{suffix}'
        break
    return start, end
