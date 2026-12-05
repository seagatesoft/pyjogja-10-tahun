import pytest

from visitingjogja_jogjaprov_go_id.dates import event_times


@pytest.mark.parametrize(('title', 'text', 'expected'), [
    ('Event (13 Desember 2026)', '', ('2026-12-13', None)),
    ('Event (4–6 September 2026)', '⏰ 10.00–21.00 WIB',
     ('2026-09-04T10:00:00+07:00', '2026-09-06T21:00:00+07:00')),
    ('Event (31 Desember 2026–2 Januari 2027)', '', ('2026-12-31', '2027-01-02')),
    ('Event (31 Desember–2 Januari 2027)', '', ('2026-12-31', '2027-01-02')),
    ('Ramadhan 1438H', 'Pelaksanaan event dimulai sejak tanggal 10 Juni hingga tanggal 2 Juli 2017.',
     ('2017-06-10', '2017-07-02')),
    ('Race (8 November 2026)', '📅 War Tiket: 19 September 2026\n⏰ Pukul: 19.00 WIB\n8 November 2026',
     ('2026-11-08', None)),
    ('Event', 'Pendaftaran sampai 30 November 2026', (None, None)),
    ('Concert (16 Mei 2026)', 'Open gate pukul 17.00 WIB\nClose gate pukul 19.00 WIB',
     ('2026-05-16', None)),
    ('Event (31 Februari 2026)', '', (None, None)),
    ('Calendar of Events November 2026', '', (None, None)),
    ('Event (1 Mei 2026)', 'Pukul 09:00–11:30',
     ('2026-05-01T09:00:00', '2026-05-01T11:30:00')),
])
def test_event_times(title, text, expected):
    assert event_times(title, text) == expected
