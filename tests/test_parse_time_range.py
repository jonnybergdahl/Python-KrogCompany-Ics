"""Tests for reading event times from titles."""

from datetime import date, datetime
from unittest.mock import patch

import pytest
from icalendar import Calendar

from krogoco_calendar import CalendarEvent, KrogocoIcs
from krogoco_calendar.krogoco_ics import _parse_time_range


@pytest.mark.parametrize(
    ("title", "expected"),
    [
        # Bare hour ranges, no "Kl"
        ("Sliver nattklubb 22-03", ("22:00", "03:00", False)),
        ("Sliver nattklubb 22 – 03", ("22:00", "03:00", False)),
        ("Lunch 11-14", ("11:00", "14:00", False)),
        ("Nattklubb 23-24", ("23:00", "00:00", False)),
        # Existing formats keep working
        ("Nyårsfest Kl.20.00-02.00", ("20:00", "02:00", False)),
        ("Fredagslunch Kl.12-17", ("12:00", "17:00", False)),
        ("Pianobar Kl.22.00, 23+", ("22:00", "23:00", False)),
        ("AW Med Quiz! Från Kl.17.00", ("17:00", None, False)),
        ("Red Velvet Rewind M Dansgolv Från 21:00", ("21:00", None, False)),
        # Things that look like ranges but are not times
        ("Studentfest", (None, None, True)),
        ("Match J-Södra", (None, None, True)),
        ("Studentkväll 18-20 år", (None, None, True)),
        ("Påskbuffé 18-21/4", (None, None, True)),
        ("Säsong 2025-2026", (None, None, True)),
        ("Quiz 30-40", (None, None, True)),
    ],
)
def test_parse_time_range(title, expected):
    assert _parse_time_range(title) == expected


def test_bare_range_past_midnight_ends_next_day():
    """A 22-03 title gives an ICS event that ends at 03:00 the next day."""
    scraper = KrogocoIcs(url="https://krogoco.se/jonkoping/kalender/", months=1)
    start, end, all_day = _parse_time_range("Sliver nattklubb 22-03")
    event = CalendarEvent(
        date=date(2025, 3, 7),
        title="Sliver nattklubb 22-03",
        url="https://krogoco.se/jonkoping/event/sliver/",
        all_day=all_day,
        start_time=start,
        end_time=end,
    )
    with patch.object(scraper, "scrape_events", return_value=[event]):
        cal = Calendar.from_ical(scraper.get_ics())

    vevent = next(iter(cal.walk("VEVENT")))
    assert vevent.decoded("dtstart") == datetime(2025, 3, 7, 22, 0)
    assert vevent.decoded("dtend") == datetime(2025, 3, 8, 3, 0)
