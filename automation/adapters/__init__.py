from .base import RawEvent, SourceAdapter
from .emedjimurje import EmedjimurjeAdapter
from .eventinfo import EventinfoAdapter
from .evento import EventoAdapter
from .medjimurski import MedjimurskiAdapter
from .mnovine import MnovineAdapter
from .prelog import PrelogAdapter

ADAPTERS: dict[str, type[SourceAdapter]] = {
    EmedjimurjeAdapter.source_name: EmedjimurjeAdapter,
    MnovineAdapter.source_name: MnovineAdapter,
    PrelogAdapter.source_name: PrelogAdapter,
    EventoAdapter.source_name: EventoAdapter,
    EventinfoAdapter.source_name: EventinfoAdapter,
    MedjimurskiAdapter.source_name: MedjimurskiAdapter,
}

__all__ = [
    "RawEvent",
    "SourceAdapter",
    "EmedjimurjeAdapter",
    "MnovineAdapter",
    "PrelogAdapter",
    "EventoAdapter",
    "EventinfoAdapter",
    "MedjimurskiAdapter",
    "ADAPTERS",
]
