"""Programmi «in arrivo» (richiesta di Enrico del 23/12/2026), in site/addons.yml:

- «in_arrivo: true», insieme a «su_richiesta: true»: il programma non è ancora pronto ma si presenta per la campagna
  commerciale, nello stesso elenco degli altri, con l'etichetta «In arrivo» nella home, nella pagina download e nella sua
  pagina; niente pacchetto né prova, solo «Richiedi informazioni».
"""
import re
import shutil

import pytest
import yaml

import build

IN_ARRIVO = "commission-management"
APP_IN_ARRIVO = "rate-updater"  # un'app (XEI App Framework) in arrivo
NORMALE = "item-generator"
CAMPI_PACCHETTO = ("versione", "data_rilascio", "origine", "tag_origine", "tag_pubblico", "file", "dimensione", "sha256",
                   "xeicore", "lingue_programma")


@pytest.fixture(scope="module")
def sito(tmp_path_factory):
    """Sito generato da una copia di site/ con una voce in arrivo."""
    cartella = tmp_path_factory.mktemp("in_arrivo")
    copia = cartella / "site"
    shutil.copytree(build.CARTELLA_SITO, copia)
    voci = yaml.safe_load((copia / "addons.yml").read_text(encoding="utf-8"))
    for voce in voci:
        voce.pop("attivo", None)
        if voce["id"] in (IN_ARRIVO, APP_IN_ARRIVO):
            for campo in CAMPI_PACCHETTO:
                voce.pop(campo, None)
            voce["su_richiesta"] = True
            voce["in_arrivo"] = True
    (copia / "addons.yml").write_text(yaml.safe_dump(voci, sort_keys=False, allow_unicode=True), encoding="utf-8")
    originale = build.CARTELLA_SITO
    build.CARTELLA_SITO = copia
    try:
        build.genera_sito(cartella / "uscita", config=build.carica_config())
        yield cartella / "uscita"
    finally:
        build.CARTELLA_SITO = originale


def _etichetta(lingua):
    return build.carica_testi(lingua)["etichetta_in_arrivo"]


def _scheda_home(testo, addon_id):
    trovato = re.search(rf'<article class="scheda">(?:(?!</article>).)*?/addons/{addon_id}\.html.*?</article>', testo,
                        re.DOTALL)
    assert trovato, addon_id
    return trovato.group(0)


def _pannello_download(testo, addon_id):
    trovato = re.search(rf'<article class="scheda download" id="{addon_id}">(.*?)</article>', testo, re.DOTALL)
    assert trovato, addon_id
    return trovato.group(1)


@pytest.mark.parametrize("lingua", ["it", "en", "de", "fr", "es", "tr"])
def test_ogni_lingua_ha_il_testo_dell_etichetta(lingua):
    assert _etichetta(lingua).strip()


def test_il_programma_in_arrivo_ha_l_etichetta_in_home_download_e_nella_sua_pagina(sito):
    for lingua in build.carica_config()["lingue"]:
        etichetta = f'<span class="etichetta-in-arrivo">{_etichetta(lingua)}</span>'
        home = (sito / lingua / "index.html").read_text(encoding="utf-8")
        download = (sito / lingua / "download.html").read_text(encoding="utf-8")
        pagina = (sito / lingua / "addons" / f"{IN_ARRIVO}.html").read_text(encoding="utf-8")
        assert etichetta in _scheda_home(home, IN_ARRIVO), lingua
        assert etichetta in _pannello_download(download, IN_ARRIVO), lingua
        assert re.search(rf"<h1>[^<]*{re.escape(etichetta)}", pagina), lingua


def test_gli_altri_programmi_non_hanno_l_etichetta(sito):
    home = (sito / "it" / "index.html").read_text(encoding="utf-8")
    download = (sito / "it" / "download.html").read_text(encoding="utf-8")
    pagina = (sito / "it" / "addons" / f"{NORMALE}.html").read_text(encoding="utf-8")
    assert "etichetta-in-arrivo" not in _scheda_home(home, NORMALE)
    assert "etichetta-in-arrivo" not in _pannello_download(download, NORMALE)
    assert "etichetta-in-arrivo" not in pagina


def test_un_programma_in_arrivo_e_anche_su_richiesta():
    # «In arrivo» vuol dire niente pacchetto da scaricare: solo «Richiedi informazioni»
    for voce in build.carica_voci():
        if voce.get("in_arrivo") is True:
            assert voce.get("su_richiesta") is True, f"{voce['id']}: in arrivo ma non su richiesta"


def test_un_app_in_arrivo_non_ha_le_istruzioni_per_estrarre_e_avviare_il_programma(sito):
    # non c'è niente da scaricare: la nota «estrai la cartella dello zip e avvia ...exe» non ha senso
    for lingua in build.carica_config()["lingue"]:
        download = (sito / lingua / "download.html").read_text(encoding="utf-8")
        nota = build.carica_testi(lingua)["download_app_installazione"].split("{programma}")[0].strip()
        assert nota not in _pannello_download(download, APP_IN_ARRIVO), lingua
