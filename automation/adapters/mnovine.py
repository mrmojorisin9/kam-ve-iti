"""Adapter: mnovine.hr/dogadjanja/ (Faza 6-7, ADR-020).

Isti WordPress "The Events Calendar" plugin kao emedjimurje.net.hr —
potvrdeno uzivo (identicni tribe-events CSS selektori, cak i preklapajuci
sadrzaj nekih dogadaja) prije pisanja ovog adaptera. Parsing logika je u
`tribe_events.TribeEventsListAdapter`. Za razliku od emedjimurje.net.hr,
ovaj izvor u listi NE prikazuje venue/opis/sliku (uvijek prazno/None) —
naslov cesto vec sadrzi lokaciju u tekstu (npr. "Notorious Festival 2026.,
SRC Trate Nedelisce"), pa extract.py svejedno ima dovoljno signala.
"""

from urllib.parse import urlparse

from .base import RawEvent
from .tribe_events import TribeEventsListAdapter


class MnovineAdapter(TribeEventsListAdapter):
    source_name = "mnovine"
    start_url = "https://www.mnovine.hr/dogadjanja/"

    def _parse_article(self, article) -> RawEvent | None:
        raw = super()._parse_article(article)
        if raw and self._is_czk_film(raw.source_url):
            return None
        return raw

    @staticmethod
    def _is_czk_film(source_url: str) -> bool:
        """Filmske/crtane projekcije Centra za kulturu Cakovec (CZK) — izvor ih
        navodi kao zasebne zapise po terminu, vlasnik ih ne zeli u portalu
        (2026-11-17). Prepoznaju se po slugu URL-a, npr.
        /dogadjaj/film-magija-2-centar-za-kulturu-cakovec-2/ (provjereno na
        izvozu iz kolovoza: svih ~35 CZK filmova ima prefiks "film-" i sufiks
        "centar-za-kulturu-cakovec"). Filmovi Doma kulture Prelog ostaju."""
        slug = urlparse(source_url).path.rstrip("/").rsplit("/", 1)[-1]
        return slug.startswith("film-") and "centar-za-kulturu-cakovec" in slug
