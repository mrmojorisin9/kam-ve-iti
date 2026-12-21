"""Adapter: medjimurski.hr/najave-dogadanja/ (Faza 6-7, korisnikov zahtjev 2026-12-21).

Portal "Vijesti iz Medimurja" — vlastita tema (kartice `article.mn-card`),
NE tribe-events. Potvrdeno uzivo (curl) prije pisanja koda:
- robots.txt dopusta dohvat (zabranjuje samo pretragu `/?s=`);
- lista je JEDNA stranica od 15 kartica; `/page/2/` vraca isti sadrzaj,
  pa paginacije nema (jedini prozor koji vidimo je ovih 15);
- datum je SAMO slobodan tekst u `.mn-when` (nema `<time datetime>`), cesto
  bez godine ("22. studenoga - 27. prosinca"), a moze sadrzavati i vrijeme
  ("12. - 25. prosinca - 16:00 h"); izvor povremeno ima tipfeler godine
  (uzivo vidjeno "2028." i "2206.") — takvi zapisi padaju izvan prozora
  [danas, danas + max_days_ahead] i prirodno se odbace;
- zapisi su ClANCI ("najave"), vecinom visednevni programi (Advent) — svaki
  clanak je jedan zapis. Status "U tijeku" zadrzan (zapocet prije danas, a
  jos traje), za razliku od tribe-events adaptera.
Kartica nema opis, pa je mjesto (`.mn-where`) ujedno jedini signal lokacije.
"""

import re
from datetime import date, timedelta

import requests
from bs4 import BeautifulSoup

from .base import RawEvent, SourceAdapter

LIST_URL = "https://medjimurski.hr/najave-dogadanja/"
USER_AGENT = "Mozilla/5.0 (compatible; KamDenesBot/1.0; +https://kamdenes.hr)"

MONTHS = {
    "sijecnja": 1, "veljace": 2, "ozujka": 3, "travnja": 4, "svibnja": 5,
    "lipnja": 6, "srpnja": 7, "kolovoza": 8, "rujna": 9, "listopada": 10,
    "studenoga": 11, "prosinca": 12,
}
_DIACRITICS = str.maketrans("čćšžđ", "ccszd")

# "12." / "12. prosinca" / "12. prosinca 2026." — mjesec i godina opcionalni
# (pocetak raspona obicno nema mjesec). Vrijeme "16:00" se ne poklapa jer iza
# broja ide ":", ne ".".
_DATE_TOKEN = re.compile(r"(\d{1,2})\.(?:\s*([A-Za-zčćšžđČĆŠŽĐ]+))?(?:\s*(\d{4})\.?)?")


def _month(word: str | None) -> int | None:
    return MONTHS.get(word.lower().translate(_DIACRITICS)) if word else None


def parse_range(text: str, today: date) -> tuple[date, date] | None:
    """Pocetak i kraj iz teksta `.mn-when`, npr. "22. studenoga - 27. prosinca"
    ili "Pet, 8. sijecnja 2027.". Godina koja nedostaje se bira tako da je
    datum najblizi danasnjem (u rasponu ~pola godine). None ako nema
    razumljivog datuma."""
    tokens = []
    for m in _DATE_TOKEN.finditer(text):
        month = _month(m.group(2))
        # "12. - ..." ili "16:00 h" ostaci: rijec iza broja koja nije mjesec
        # (npr. "h") ne smije se uzeti kao mjesec; broj bez mjeseca ostaje
        # samo ako je to pocetak raspona (rjesava se ispod).
        tokens.append((int(m.group(1)), month, int(m.group(3)) if m.group(3) else None))
    tokens = [t for t in tokens if t[1] is not None or t[2] is None]
    if not tokens:
        return None

    end_day, end_month, end_year = tokens[-1]
    if end_month is None:
        return None
    if end_year is None:
        end_year = _nearest_year(end_day, end_month, today)
    try:
        end = date(end_year, end_month, end_day)
    except ValueError:
        return None

    if len(tokens) == 1:
        return end, end

    start_day, start_month, start_year = tokens[0]
    start_month = start_month or end_month
    if start_year is None:
        start_year = end_year if start_month <= end_month else end_year - 1
    try:
        start = date(start_year, start_month, start_day)
    except ValueError:
        return None
    return (start, end) if start <= end else None


def _nearest_year(day: int, month: int, today: date) -> int:
    best = today.year
    best_gap = None
    for year in (today.year - 1, today.year, today.year + 1):
        try:
            gap = abs((date(year, month, day) - today).days)
        except ValueError:
            continue
        if best_gap is None or gap < best_gap:
            best, best_gap = year, gap
    return best


class MedjimurskiAdapter(SourceAdapter):
    source_name = "medjimurski"

    # Isti obrazac kao ostali adapteri — bez Claude troska za dogadaje
    # predaleko u buducnosti.
    max_days_ahead = 30

    def fetch_raw_events(self) -> list[RawEvent]:
        response = requests.get(
            LIST_URL, headers={"User-Agent": USER_AGENT}, timeout=20
        )
        response.raise_for_status()
        # Isti encoding oprez kao ostali adapteri (dijakritike).
        response.encoding = "utf-8"
        soup = BeautifulSoup(response.text, "html.parser")

        today = date.today()
        cutoff = today + timedelta(days=self.max_days_ahead)

        events: list[RawEvent] = []
        seen_urls: set[str] = set()
        for article in soup.select("article.mn-card"):
            raw = self._parse_article(article, today)
            if raw is None or raw.source_url in seen_urls:
                continue
            start = date.fromisoformat(raw.start_date_hint) if raw.start_date_hint else None
            if start and start > cutoff:
                continue
            seen_urls.add(raw.source_url)
            events.append(raw)
        return events

    def _parse_article(self, article, today: date) -> RawEvent | None:
        title_link = article.select_one(".mn-title a[href]")
        when_el = article.select_one(".mn-when .mn-ico-txt")
        if not title_link or not when_el:
            return None

        date_text = when_el.get_text(" ", strip=True)
        parsed = parse_range(date_text, today)
        if parsed is None:
            return None
        start, end = parsed
        if end < today:
            return None  # vec zavrsio

        where_el = article.select_one(".mn-where")
        img_el = article.select_one("img.mn-img")

        return RawEvent(
            source_name=self.source_name,
            source_url=title_link["href"],
            title=title_link.get_text(strip=True),
            date_text=date_text,
            location_text=where_el.get_text(" ", strip=True) if where_el else "",
            excerpt=None,
            image_url=img_el.get("src") if img_el else None,
            start_date_hint=start.isoformat(),
        )
