"""Documentazione ufficiale mai nello store (decisioni di Ivan del 30/11/2026): né nel sito pubblico, né nell'anteprima,
né nel repository, nessun manuale, guida di installazione, nota di rilascio o PDF. Le schermate dei programmi restano."""
import re
import subprocess

import pytest

import build


@pytest.fixture(scope="module", autouse=True)
def _tutti_i_programmi(tutti_attivi):
    """Anche i programmi spenti."""


@pytest.fixture(scope="module", params=["pubblico", "anteprima"])
def sito(request, tmp_path_factory):
    cartella = tmp_path_factory.mktemp(request.param)
    build.genera_sito(cartella, anteprima=request.param == "anteprima")
    return cartella


def test_nessuna_pagina_di_documentazione_e_nessun_pdf(sito):
    for lingua in build.carica_config()["lingue"]:
        assert not (sito / lingua / "manuali").exists(), lingua
        assert not (sito / lingua / "note").exists(), lingua
        assert not (sito / lingua / "manuali.html").exists(), lingua
    assert not list(sito.rglob("*.pdf"))
    assert not (sito / "static" / "manuali").exists()


def test_nessun_collegamento_alla_documentazione(sito):
    for pagina in sito.rglob("*.html"):
        testo = pagina.read_text(encoding="utf-8")
        for vietato in ("/manuali/", "/note/", "manuali.html", "note-rilascio-"):
            assert vietato not in testo, (pagina, vietato)
        assert not re.search(r'(?:href|src)="[^"]*\.pdf"', testo), pagina


def test_le_schermate_dei_programmi_restano(sito):
    assert list((sito / "static" / "schermate").glob("*/*.png"))
    assert "/static/schermate/" in (sito / "it" / "download.html").read_text(encoding="utf-8")


def test_nel_repository_nessun_file_di_documentazione():
    file = subprocess.run(["git", "ls-files"], cwd=build.CARTELLA_SITO.parent, capture_output=True, text=True,
                          check=True).stdout.splitlines()
    for percorso in file:
        assert not percorso.lower().endswith(".pdf"), percorso
        parti = percorso.split("/")
        if parti[:2] == ["site", "content"]:
            assert "manuali" not in parti and "note" not in parti, percorso
            assert parti[2] not in ("_img", "_file"), percorso



# Niente rimandi alle note di rilascio (non ci sono nello store). Manuale e guida si possono nominare solo come
# documenti che XEI manda ai clienti (testi del Coordinatore Documentazione): i collegamenti li blocca il test sopra.
NOTE = {"it": "note di rilascio", "en": "release notes", "fr": "notes de version", "de": "Versionshinweise",
        "es": "notas de la versión", "tr": "sürüm notları"}


def test_nessun_testo_rimanda_alle_note_di_rilascio(sito):
    import html as modulo_html
    for lingua, parola in NOTE.items():
        for pagina in (sito / lingua).rglob("*.html"):
            testo = modulo_html.unescape(re.sub(r"<[^>]+>", " ", pagina.read_text(encoding="utf-8"))).lower()
            assert parola.lower() not in testo, (pagina, parola)


def test_la_pagina_download_dice_che_la_guida_la_manda_xei(sito):
    from markupsafe import escape
    for lingua in build.carica_config()["lingue"]:
        testo = (sito / lingua / "download.html").read_text(encoding="utf-8")
        assert str(escape(build.carica_testi(lingua)["download_guida_inviata"])) in testo, lingua
