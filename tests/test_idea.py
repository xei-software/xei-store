"""«Dai forma alla tua idea» (richiesta di Ivan del 30/11/2026, specifica in xei-trial-service docs/idea-specifica.md):
un modulo con allegati che il servizio (POST /api/idea) manda a info@. Si pubblica solo con «servizio_idee» in config."""
import re

import pytest
from markupsafe import escape

import build

SERVIZIO = "https://xei-prove.example/api/idea"
CHIAVI = ("idea_titolo", "idea_sottotitolo", "idea_pulsante", "idea_menu", "idea_nome", "idea_azienda", "idea_email",
          "idea_email_aiuto", "idea_telefono", "idea_testo", "idea_testo_aiuto", "idea_allegati", "idea_allegati_aiuto",
          "idea_informativa", "idea_invia", "idea_ricevuta_titolo", "idea_ricevuta_testo", "idea_non_valida_titolo",
          "idea_motivo_file", "idea_motivo_dimensione", "idea_motivo_dati", "idea_torna", "idea_non_riuscita_titolo",
          "idea_non_riuscita_testo", "idea_troppi_file")


def _h(testo):
    return str(escape(testo))


@pytest.fixture(scope="module")
def sito(tmp_path_factory):
    cartella = tmp_path_factory.mktemp("idea")
    build.genera_sito(cartella, config={**build.carica_config(), "servizio_idee": SERVIZIO})
    return cartella


def _leggi(sito, *parti):
    return sito.joinpath(*parti).read_text(encoding="utf-8")


def test_ogni_lingua_ha_i_testi():
    for lingua in build.carica_config()["lingue"]:
        testi = build.carica_testi(lingua)
        for chiave in CHIAVI:
            assert str(testi.get(chiave, "")).strip(), (lingua, chiave)


def test_il_modulo_invia_al_servizio_con_gli_allegati(sito):
    for lingua in build.carica_config()["lingue"]:
        pagina = _leggi(sito, lingua, "idea.html")
        modulo = re.search(r'<form[^>]*id="modulo-idea".*?</form>', pagina, re.S).group(0)
        assert f'action="{SERVIZIO}"' in modulo
        assert 'method="post"' in modulo and 'enctype="multipart/form-data"' in modulo
        for campo in ("nome", "azienda", "email", "idea", "informativa"):
            assert re.search(rf'name="{campo}"[^>]*required', modulo), (lingua, campo)
        assert not re.search(r'name="telefono"[^>]*required', modulo)
        allegati = re.search(r'<input[^>]*name="allegati"[^>]*>', modulo).group(0)
        assert "multiple" in allegati
        assert 'accept=".pdf,.docx,.xlsx,.png,.jpg,.jpeg,.txt,.csv"' in allegati
        assert f'name="lingua" value="{lingua}"' in modulo
        assert re.search(r'<div class="trappola" aria-hidden="true">.*name="sito_web"', modulo, re.S)
        assert f'href="/{lingua}/privacy.html"' in modulo


def test_nessuno_script_o_contenuto_di_altri_siti(sito):
    pagina = _leggi(sito, "it", "idea.html")
    for src in re.findall(r'<script[^>]*src="([^"]+)"', pagina):
        assert src.startswith("/static/"), src
    assert "<script>" not in pagina


def test_la_home_e_il_menu_portano_alla_pagina(sito):
    testi = build.carica_testi("it")
    home = _leggi(sito, "it", "index.html")
    assert _h(testi["idea_titolo"]) in home
    assert 'href="/it/idea.html"' in home
    download = _leggi(sito, "it", "download.html")
    assert re.search(r'<nav class="menu".*href="/it/idea.html".*</nav>', download, re.S)


def test_pagine_di_esito(sito):
    for lingua in build.carica_config()["lingue"]:
        testi = build.carica_testi(lingua)
        assert _h(testi["idea_ricevuta_testo"]) in _leggi(sito, lingua, "idea-ricevuta.html")
        assert _h(testi["idea_non_riuscita_testo"]) in _leggi(sito, lingua, "idea-non-riuscita.html")
        non_valida = _leggi(sito, lingua, "idea-non-valida.html")
        for motivo in ("file", "dimensione", "dati"):
            # un messaggio per motivo, scelto dallo script tra quelli fissi: niente dall'indirizzo finisce nella pagina
            assert f'data-motivo="{motivo}"' in non_valida
            assert _h(testi[f"idea_motivo_{motivo}"]) in non_valida
        assert f'href="/{lingua}/idea.html"' in non_valida


def test_lo_script_della_pagina_non_scrive_html_e_controlla_i_file():
    script = (build.CARTELLA_SITO / "static" / "js" / "idea.js").read_text(encoding="utf-8")
    for vietato in ("innerHTML", "outerHTML", "insertAdjacentHTML", "document.write", "eval(", "localStorage"):
        assert vietato not in script, vietato
    assert "5" in script and "10 * 1024 * 1024" in script


def test_senza_servizio_idee_la_pagina_non_c_e(tmp_path):
    build.genera_sito(tmp_path, config={k: v for k, v in build.carica_config().items() if k != "servizio_idee"})
    assert not (tmp_path / "it" / "idea.html").exists()
    assert "idea.html" not in _leggi(tmp_path, "it", "index.html")


def test_con_la_pagina_pubblica_l_informativa_parla_delle_idee():
    # Il modulo rimanda all'informativa: con «servizio_idee» acceso la privacy approvata di ogni lingua deve avere il
    # paragrafo «Dai forma alla tua idea» (revisione del Coordinatore Documentazione, 12 mesi), con il titolo della sezione.
    config = build.carica_config()
    if not config.get("servizio_idee"):
        pytest.skip("pagina delle idee spenta")
    for lingua in config["lingue"]:
        intestazione, corpo, tradotto = build.leggi_contenuto(lingua, "pagine/privacy.md", config["lingua_predefinita"])
        assert intestazione.get("stato") == "approvato" and tradotto, lingua
        assert build.carica_testi(lingua)["idea_titolo"] in corpo, lingua
