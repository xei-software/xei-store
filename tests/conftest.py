"""Fixture comuni dei test."""
import pytest

import build


@pytest.fixture(scope="module")
def tutti_attivi():
    """Riaccende le voci spente («attivo: false») di addons.yml.

    Serve ai test che provano il generatore con i programmi veri come esempio: restano validi anche quando un
    programma è spento sul sito (per esempio durante un controllo).
    """
    originale = build.carica_voci
    with pytest.MonkeyPatch.context() as patch:
        patch.setattr(build, "carica_voci",
                      lambda: [{k: v for k, v in voce.items() if k != "attivo"} for voce in originale()])
        yield


@pytest.fixture(scope="session", autouse=True)
def _sito_senza_manutenzione():
    """I test provano il sito normale anche quando in config.yml sono accese la manutenzione o le sole richieste
    (test_manutenzione.py e test_solo_richieste.py le provano a parte, passando la configurazione)."""
    originale = build.carica_config
    with pytest.MonkeyPatch.context() as patch:
        patch.setattr(build, "carica_config",
                      lambda: {k: v for k, v in originale().items() if k not in ("manutenzione", "solo_richieste")})
        yield

