// «Dai forma alla tua idea»: nel modulo avvisa prima dell'invio se gli allegati sono più di 5 o oltre 10 MB (la regola
// vera la applica il servizio); nella pagina «non valida» mostra solo il messaggio del motivo (?motivo=), scelto tra
// quelli fissi della pagina. Niente HTML scritto dallo script, niente dati salvati nel browser.
(function () {
  "use strict";
  var MASSIMO_FILE = 5;
  var MASSIMO_BYTE = 10 * 1024 * 1024;

  var modulo = document.getElementById("modulo-idea");
  if (modulo) {
    var allegati = modulo.querySelector('input[name="allegati"]');
    var avviso = document.getElementById("idea-avviso");
    modulo.addEventListener("submit", function (evento) {
      var file = allegati.files || [];
      var totale = 0;
      for (var i = 0; i < file.length; i++) { totale += file[i].size; }
      if (file.length > MASSIMO_FILE || totale > MASSIMO_BYTE) {
        evento.preventDefault();
        avviso.textContent = modulo.getAttribute("data-troppi-file");
        avviso.hidden = false;
      }
    });
  }

  var motivi = document.querySelectorAll("p.motivo[data-motivo]");
  if (motivi.length) {
    var scelto = new URLSearchParams(window.location.search).get("motivo");
    var trovato = false;
    motivi.forEach(function (p) { if (p.getAttribute("data-motivo") === scelto) { trovato = true; } });
    // motivo sconosciuto o assente: si lasciano tutti i messaggi
    motivi.forEach(function (p) { p.hidden = trovato && p.getAttribute("data-motivo") !== scelto; });
  }
})();
