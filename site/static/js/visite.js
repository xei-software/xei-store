// Conta le visite senza cookie e senza salvare nulla nel browser: avvisa il servizio di XEI che una pagina è stata
// aperta, con il solo nome del sito di provenienza e i parametri utm. Il paese lo ricava il servizio, che non conserva
// l'indirizzo IP. Se l'avviso non parte la pagina funziona lo stesso.
(function () {
  "use strict";
  var servizio = document.currentScript.getAttribute("data-servizio");
  if (!navigator.sendBeacon || navigator.webdriver) { return; }

  // GitHub Pages apre la stessa pagina con e senza «index.html» e «.html»: un nome solo
  function nomePagina() {
    var percorso = location.pathname.replace(/index\.html$/, "");
    return /\/[^/.]+$/.test(percorso) ? percorso + ".html" : percorso;
  }

  function sitoDiProvenienza() {
    try {
      return document.referrer ? new URL(document.referrer).hostname : "";
    } catch (errore) {
      return "";
    }
  }

  function avvisa(tipo, provenienza) {
    var parametri = new URLSearchParams(location.search);
    var dati = { tipo: tipo, pagina: nomePagina(), da: provenienza };
    ["utm_source", "utm_medium", "utm_campaign"].forEach(function (nome) {
      var valore = parametri.get(nome);
      if (valore) { dati[nome] = valore.slice(0, 60); }
    });
    navigator.sendBeacon(servizio, JSON.stringify(dati));
  }

  // ricaricare la pagina o tornare indietro non è una visita nuova
  var apertura = performance.getEntriesByType("navigation")[0];
  if (!apertura || apertura.type === "navigate") {
    avvisa("pagina", sitoDiProvenienza());
  }

  document.addEventListener("click", function (evento) {
    var pulsante = evento.target.closest && evento.target.closest('a[data-azione="prova"], a[data-azione="richiesta"]');
    if (pulsante) { avvisa("scarica", location.hostname); }
  });
})();
