// Pagina download: galleria delle schermate e pulsanti "Scarica gratis" / "Acquista".
// Se la pagina ha le condizioni d'uso, i pulsanti chiedono prima di accettarle (due spunte).
// Solo richieste: "Scarica gratis" (data-azione="richiesta") mostra prima l'avviso del pagamento online, poi il modulo.
// Senza JavaScript i link funzionano lo stesso: aprono il modulo o l'email, la prima schermata si apre da sola.
(function () {
  "use strict";

  var galleria = document.querySelector("dialog.galleria");
  if (galleria && galleria.showModal) {
    preparaGalleria(galleria);
  }
  preparaPulsanti(document.querySelector("dialog.condizioni"), document.querySelector("dialog.avviso-richieste"));

  function preparaGalleria(finestra) {
    var immagine = finestra.querySelector("img");
    var conteggio = finestra.querySelector(".galleria-conteggio");
    var precedente = finestra.querySelector(".galleria-precedente");
    var successiva = finestra.querySelector(".galleria-successiva");
    var elenco = [];
    var posizione = 0;

    function mostra(numero) {
      posizione = (numero + elenco.length) % elenco.length;  // dall'ultima si torna alla prima e viceversa
      immagine.src = elenco[posizione];
      conteggio.textContent = (posizione + 1) + " / " + elenco.length;
      precedente.hidden = successiva.hidden = elenco.length < 2;
    }

    document.querySelectorAll("a.anteprima").forEach(function (link) {
      link.addEventListener("click", function (evento) {
        evento.preventDefault();
        elenco = link.getAttribute("data-immagini").split(" ");
        immagine.alt = link.querySelector("img").alt;
        mostra(0);
        finestra.showModal();
      });
    });
    precedente.addEventListener("click", function () { mostra(posizione - 1); });
    successiva.addEventListener("click", function () { mostra(posizione + 1); });
    finestra.querySelector(".galleria-chiudi").addEventListener("click", function () { finestra.close(); });
    finestra.addEventListener("keydown", function (evento) {
      if (evento.key === "ArrowLeft") { mostra(posizione - 1); }
      if (evento.key === "ArrowRight") { mostra(posizione + 1); }
    });
    // un clic fuori dall'immagine (sullo sfondo scuro) chiude la galleria
    finestra.addEventListener("click", function (evento) {
      if (evento.target === finestra) { finestra.close(); }
    });
  }

  // Apre il link del pulsante: le email nella stessa pagina, il modulo in una nuova scheda.
  function apri(indirizzo) {
    if (indirizzo.indexOf("mailto:") === 0) {
      location.href = indirizzo;
    } else {
      window.open(indirizzo, "_blank", "noopener");
    }
  }

  // "Scarica gratis": modulo per il codice di prova e, subito dopo, il pacchetto. "Acquista": modulo o email.
  function esegui(pulsante) {
    var azione = pulsante.getAttribute("data-azione");
    // pagine del sito (modulo della prova) e pacchetto dalla pagina «Richiesta ricevuta»: nella stessa scheda
    if (azione === "scarica" || pulsante.host === location.host) {
      location.href = pulsante.href;
      return;
    }
    apri(pulsante.href);
    var pacchetto = pulsante.getAttribute("data-pacchetto");
    if (pulsante.getAttribute("data-azione") === "prova" && pacchetto) {
      // il pacchetto arriva come allegato: la pagina resta dov'è
      setTimeout(function () { location.href = pacchetto; }, 300);
    }
  }

  function preparaPulsanti(condizioni, avviso) {
    var pulsanti = document.querySelectorAll("a[data-azione]");
    var conAvviso = avviso && avviso.showModal;
    var inAttesa = null;   // il pulsante premuto mentre l'avviso è aperto

    // il passo dopo l'avviso: condizioni d'uso (se ci sono), poi il link
    var prosegui = function (pulsante) { esegui(pulsante); };

    if (conAvviso) {
      avviso.querySelector('[value="chiudi"]').addEventListener("click", function () { avviso.close(); });
      avviso.querySelector('[value="continua"]').addEventListener("click", function () {
        avviso.close();
        prosegui(inAttesa);
      });
    }

    function premuto(pulsante, evento) {
      evento.preventDefault();
      if (conAvviso && pulsante.getAttribute("data-azione") === "richiesta") {
        inAttesa = pulsante;
        avviso.showModal();
        return;
      }
      prosegui(pulsante);
    }

    if (!condizioni || !condizioni.showModal) {
      pulsanti.forEach(function (pulsante) {
        pulsante.addEventListener("click", function (evento) { premuto(pulsante, evento); });
      });
      return;
    }

    var spunte = condizioni.querySelectorAll('input[type="checkbox"]');
    var continua = condizioni.querySelector('[value="continua"]');
    var scelto = null;

    function aggiorna() {
      continua.disabled = !Array.prototype.every.call(spunte, function (spunta) { return spunta.checked; });
    }

    spunte.forEach(function (spunta) { spunta.addEventListener("change", aggiorna); });
    prosegui = function (pulsante) {
      scelto = pulsante;
      spunte.forEach(function (spunta) { spunta.checked = false; });  // si accetta ogni volta
      aggiorna();
      condizioni.showModal();
    };
    pulsanti.forEach(function (pulsante) {
      pulsante.addEventListener("click", function (evento) { premuto(pulsante, evento); });
    });
    condizioni.querySelector('[value="annulla"]').addEventListener("click", function () { condizioni.close(); });
    continua.addEventListener("click", function () {
      condizioni.close();
      if (scelto && scelto.tagName === "FORM") {
        segnaAccettato(scelto, condizioni);
        scelto.submit();
        return;
      }
      // verso il modulo della prova: la pagina dell'applicazione sa che condizioni e privacy sono già accettate
      if (scelto.getAttribute("data-azione") === "prova" && scelto.host === location.host && scelto.hash === "#prova") {
        location.href = scelto.href.replace("#prova", "#prova-accettato");
        return;
      }
      esegui(scelto);
    });
    preparaModulo(condizioni, function (modulo) {
      scelto = modulo;
      spunte.forEach(function (spunta) { spunta.checked = false; });
      aggiorna();
      condizioni.showModal();
    });
  }

  // Modulo della prova con le condizioni d'uso: la privacy si accetta nella finestra, non nel modulo.
  function segnaAccettato(modulo, condizioni) {
    modulo.querySelector('input[name="informativa"]').checked = true;
    modulo.querySelector('input[name="condizioni"]').value = condizioni.getAttribute("data-versione") || "";
    modulo.setAttribute("data-accettato", "si");
  }

  function preparaModulo(condizioni, apriFinestra) {
    var modulo = document.getElementById("modulo-prova");
    if (!modulo) {
      return;
    }
    var spuntaModulo = modulo.querySelector(".informativa-modulo");
    if (spuntaModulo) {
      spuntaModulo.hidden = true;
      spuntaModulo.querySelector("input").required = false;
    }
    if (location.hash === "#prova-accettato") {
      segnaAccettato(modulo, condizioni);
      history.replaceState(null, "", location.pathname + location.search + "#prova");
      document.getElementById("prova").scrollIntoView();
    }
    // chi arriva al modulo senza la finestra (link diretto) la vede all'invio, dopo i controlli del modulo
    modulo.addEventListener("submit", function (evento) {
      if (modulo.getAttribute("data-accettato") !== "si") {
        evento.preventDefault();
        apriFinestra(modulo);
      }
    });
  }
})();
