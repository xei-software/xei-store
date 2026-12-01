"""Solo richieste (decisione di Ivan del 30/11/2026): fino al pagamento online non si scarica nulla dal sito.
«Scarica gratis» mostra l'avviso e porta al modulo, che si compila con i dati della società; la richiesta arriva a XEI
per email (servizio delle prove con SoloRichieste). Si accende con «solo_richieste: true» in site/config.yml."""
import re

import pytest
from markupsafe import escape

import build

SERVIZIO = "https://xei-prove.example/api/richiesta"


@pytest.fixture(scope="module", autouse=True)
def _tutti_i_programmi(tutti_attivi):
    """Anche i programmi spenti: qui si prova il generatore, non quali programmi sono sul sito."""


@pytest.fixture(scope="module")
def sito(tmp_path_factory):
    cartella = tmp_path_factory.mktemp("solo-richieste")
    build.genera_sito(cartella, config={**build.carica_config(), "servizio_prove": SERVIZIO, "solo_richieste": True})
    return cartella


def _pagine(sito):
    return [p for p in sito.rglob("*.html")]


def _leggi(sito, *parti):
    return sito.joinpath(*parti).read_text(encoding="utf-8")


def _h(testo):
    """Il testo come lo scrive Jinja nella pagina (apostrofi e virgolette come entità HTML)."""
    return str(escape(testo))


def test_nessuna_pagina_porta_a_un_pacchetto(sito):
    for pagina in _pagine(sito):
        testo = pagina.read_text(encoding="utf-8")
        assert "releases/download" not in testo, pagina
        assert "data-pacchetto" not in testo, pagina
        assert 'data-azione="scarica"' not in testo, pagina


def test_ogni_lingua_ha_l_avviso_e_i_testi_delle_richieste():
    for lingua in build.carica_config()["lingue"]:
        testi = build.carica_testi(lingua)
        for chiave in ("richieste_avviso", "richieste_modulo_titolo", "richieste_modulo_intro",
                       "richieste_email_aiuto", "richieste_ricevuta"):
            assert testi.get(chiave, "").strip(), (lingua, chiave)
        # decisione di Ivan ed Enrico del 01/12/2026 (Issue 19 di xei-core): sul sito nessuna data della vendita online
        assert not re.search(r"\b20\b|2026", testi["richieste_avviso"]), lingua
        assert "richieste_avviso_nuovi" not in testi, lingua


def test_scarica_gratis_apre_l_avviso_e_porta_al_modulo(sito):
    for lingua in build.carica_config()["lingue"]:
        testi = build.carica_testi(lingua)
        for addon in build.addons_con_pacchetto():
            for pagina in (_leggi(sito, lingua, "addons", f"{addon['id']}.html"), _leggi(sito, lingua, "download.html")):
                pulsante = re.search(rf'<a class="pulsante" href="[^"]*{addon["id"]}\.html#prova" data-azione="richiesta">', pagina)
                assert pulsante, (lingua, addon["id"])
                avviso = re.search(r'<dialog class="avviso-richieste".*?</dialog>', pagina, re.S)
                assert avviso, (lingua, addon["id"])
                assert _h(testi["richieste_avviso"]) in avviso.group(0)


def test_il_modulo_resta_e_dice_che_ci_si_sente_per_email(sito):
    testi = build.carica_testi("it")
    for addon in build.addons_con_pacchetto():
        pagina = _leggi(sito, "it", "addons", f"{addon['id']}.html")
        assert f'action="{SERVIZIO}"' in pagina
        for campo in ("azienda", "partitaIva", "email"):
            assert re.search(rf'name="{campo}"[^>]*required', pagina), campo
        modulo = re.search(r'<section class="modulo-prova" id="prova">.*?</section>', pagina, re.S).group(0)
        assert _h(testi["richieste_modulo_titolo"]) in modulo
        assert _h(testi["richieste_modulo_intro"]) in modulo
        assert _h(testi["richieste_avviso"]) in modulo          # anche senza JavaScript l'avviso si legge
        assert testi["modulo_intro"].split("{")[0] not in modulo


def test_la_ricevuta_non_ha_il_download(sito):
    for lingua in build.carica_config()["lingue"]:
        testi = build.carica_testi(lingua)
        ricevuta = _leggi(sito, lingua, "richiesta-ricevuta.html")
        assert _h(testi["richieste_ricevuta"]) in ricevuta
        assert _h(testi["ricevuta_scarica"]) not in ricevuta


def test_la_pagina_download_non_promette_il_codice_ne_il_pacchetto(sito):
    testi = build.carica_testi("it")
    pagina = _leggi(sito, "it", "download.html")
    assert _h(testi["richieste_avviso"]) in pagina
    assert testi["download_passo2"].split("{")[0] not in pagina
    assert _h(testi["download_dimensione"]) not in pagina


def test_senza_solo_richieste_il_sito_resta_com_era(tmp_path):
    build.genera_sito(tmp_path, config={**build.carica_config(), "servizio_prove": SERVIZIO, "solo_richieste": False})
    pagina = _leggi(tmp_path, "it", "download.html")
    assert 'data-azione="richiesta"' not in pagina
    assert "avviso-richieste" not in pagina
    assert 'data-azione="scarica"' in _leggi(tmp_path, "it", "richiesta-ricevuta.html")


def test_lo_script_mostra_l_avviso_prima_di_proseguire():
    script = (build.CARTELLA_SITO / "static" / "js" / "sito.js").read_text(encoding="utf-8")
    assert 'dialog.avviso-richieste' in script
    assert '"richiesta"' in script


def test_il_codice_della_societa_e_facoltativo_e_la_nota_della_prova_dal_programma_non_c_e(sito):
    # con i download sospesi chi visita il sito non ha il programma, quindi non ha il codice della società
    for lingua in build.carica_config()["lingue"]:
        testi = build.carica_testi(lingua)
        assert testi.get("richieste_codice_aiuto", "").strip(), lingua
        for addon in build.addons_con_pacchetto():
            pagina = _leggi(sito, lingua, "addons", f"{addon['id']}.html")
            campo = re.search(r'<input[^>]*name="codiceSocieta"[^>]*>', pagina)
            if campo:
                assert "required" not in campo.group(0), (lingua, addon["id"])
                assert _h(testi["richieste_codice_aiuto"]) in pagina
        download = _leggi(sito, lingua, "download.html")
        assert _h(testi["prova_dal_programma"]) not in download, lingua


def test_almeno_un_add_on_ha_il_campo_del_codice(sito):
    # gli add-on con XEICore 1.3: il campo c'è (si può scrivere), ma non è obbligatorio
    pagine = [_leggi(sito, "it", "addons", f"{a['id']}.html") for a in build.addons_con_pacchetto()]
    assert any('name="codiceSocieta"' in p for p in pagine)


def test_con_solo_richieste_il_workflow_non_crea_release():
    # niente scaricabile fino al pagamento online: il workflow salta la creazione delle Release
    import yaml
    flusso = yaml.safe_load((build.CARTELLA_SITO.parent / ".github" / "workflows" / "release.yml").read_text(encoding="utf-8"))
    passi = flusso["jobs"]["release"]["steps"]
    crea = next(p for p in passi if p.get("name") == "Crea le Release mancanti")
    assert crea.get("if") == "steps.sospesi.outputs.sospesi == 'no'"
    controllo = next(p for p in passi if p.get("id") == "sospesi")
    assert "solo_richieste" in controllo["run"]
