"""Visite del sito senza cookie (richiesta di Enrico del 24/12/2026): lo script avvisa il servizio delle prove
(POST /api/visita). Si accende con «servizio_visite» in site/config.yml, insieme all'informativa nuova."""
import json
import re
import shutil
import subprocess

import pytest

import build

SERVIZIO = "https://servizio.example/api/visita"
SCRIPT = build.CARTELLA_SITO / "static" / "js" / "visite.js"
# La frase dell'informativa di prima: con il conteggio acceso non è più vera.
SENZA_STATISTICHE = {
    "it": "non raccoglie statistiche",
    "en": "does not collect browsing statistics",
    "fr": "ne collecte pas de statistiques",
    "de": "erhebt keine Nutzungsstatistiken",
    "es": "no recoge estadísticas",
    "tr": "gezinme istatistiği toplamaz",
}


def _config(**altro):
    return {**build.carica_config(), "servizio_visite": SERVIZIO, **altro}


@pytest.fixture(scope="module")
def sito(tmp_path_factory):
    cartella = tmp_path_factory.mktemp("visite")
    build.genera_sito(cartella, config=_config())
    return cartella


def _tag(pagina):
    return re.findall(r"<script[^>]*visite\.js[^>]*>", pagina.read_text(encoding="utf-8"))


def test_ogni_pagina_ha_lo_script_una_volta(sito):
    pagine = [p for p in sito.rglob("*.html") if p.name != "404.html"]
    assert len(pagine) > 50
    for pagina in pagine:
        assert len(_tag(pagina)) == 1 and f'data-servizio="{SERVIZIO}"' in _tag(pagina)[0], pagina


def test_nella_scelta_della_lingua_l_avviso_parte_prima_del_rimando(sito):
    # il rimando fa perdere la provenienza: lo script dev'essere prima, e senza «defer»
    testo = (sito / "index.html").read_text(encoding="utf-8")
    assert testo.index("visite.js") < testo.index("location.replace")
    assert "defer" not in _tag(sito / "index.html")[0]


def test_spento_senza_indirizzo_del_servizio(tmp_path):
    build.genera_sito(tmp_path, config=_config(servizio_visite=""))
    assert not any(_tag(p) for p in tmp_path.rglob("*.html"))


def test_l_anteprima_interna_non_conta(tmp_path):
    build.genera_sito(tmp_path, config=_config(), anteprima=True)
    assert not any(_tag(p) for p in tmp_path.rglob("*.html"))


def test_acceso_solo_con_l_informativa_nuova():
    config = build.carica_config()
    if not config.get("servizio_visite"):
        pytest.skip("conteggio delle visite spento")
    for lingua in config["lingue"]:
        intestazione, corpo, tradotto = build.leggi_contenuto(lingua, "pagine/privacy.md", config["lingua_predefinita"])
        testo = " ".join(corpo.split())
        assert intestazione["stato"] == "approvato" and tradotto, lingua
        assert SENZA_STATISTICHE[lingua] not in testo and "24" in testo, lingua


def test_lo_script_non_salva_nulla_nel_browser():
    testo = SCRIPT.read_text(encoding="utf-8")
    for vietato in ("document.cookie", "localStorage", "sessionStorage", "indexedDB", "innerHTML", "fingerprint", "canvas"):
        assert vietato not in testo, vietato


def _esegui(percorso="/it/download.html", ricerca="", provenienza="", apertura="navigate", webdriver=False, clic=None):
    """Esegue lo script con un browser finto e restituisce gli avvisi mandati."""
    nodo = shutil.which("node")
    if not nodo:
        pytest.skip("Node.js non installato")
    finto = f"""
      const avvisi = [];
      let alClic = null;
      const location = {{ pathname: {json.dumps(percorso)}, search: {json.dumps(ricerca)}, hostname: "store.xeisrl.com" }};
      const navigator = {{ webdriver: {json.dumps(webdriver)}, sendBeacon: (a, d) => avvisi.push([a, JSON.parse(d)]) }};
      const performance = {{ getEntriesByType: () => [{{ type: {json.dumps(apertura)} }}] }};
      const document = {{ referrer: {json.dumps(provenienza)}, currentScript: {{ getAttribute: () => {json.dumps(SERVIZIO)} }},
                          addEventListener: (nome, f) => {{ alClic = f; }} }};
      new Function("document", "navigator", "location", "performance", require("fs").readFileSync({json.dumps(str(SCRIPT))}, "utf8"))
        (document, navigator, location, performance);
      const azione = {json.dumps(clic)};
      if (azione !== null) {{ alClic({{ target: {{ closest: s => s.includes('"' + azione + '"') ? {{}} : null }} }}); }}
      console.log(JSON.stringify(avvisi));
    """
    esito = subprocess.run([nodo, "-e", finto], capture_output=True, text=True, encoding="utf-8", timeout=30, check=True)
    return json.loads(esito.stdout)


def test_avviso_con_il_solo_nome_del_sito_di_provenienza():
    avvisi = _esegui(ricerca="?utm_source=newsletter&email=mario@esempio.it",
                     provenienza="https://www.google.com/search?q=dato+privato")
    assert avvisi == [[SERVIZIO, {"tipo": "pagina", "pagina": "/it/download.html", "da": "www.google.com",
                                  "utm_source": "newsletter"}]]


@pytest.mark.parametrize("percorso, atteso", [
    ("/it/index.html", "/it/"), ("/it/", "/it/"), ("/", "/"), ("/it/download", "/it/download.html")])
def test_la_stessa_pagina_ha_un_nome_solo(percorso, atteso):
    assert _esegui(percorso=percorso)[0][1]["pagina"] == atteso


@pytest.mark.parametrize("caso", [{"apertura": "reload"}, {"apertura": "back_forward"}, {"webdriver": True}])
def test_ricaricare_o_tornare_indietro_non_conta(caso):
    assert _esegui(**caso) == []


@pytest.mark.parametrize("azione, attesi", [("prova", 2), ("richiesta", 2), ("acquisto", 1)])
def test_clic_su_scarica_gratis(azione, attesi):
    avvisi = _esegui(clic=azione)
    assert len(avvisi) == attesi
    if attesi == 2:
        assert avvisi[1][1] == {"tipo": "scarica", "pagina": "/it/download.html", "da": "store.xeisrl.com"}
