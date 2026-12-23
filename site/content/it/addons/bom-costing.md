---
title: XEI BomCosting per SAP Business One – Valorizzazione delle distinte base
description: Calcola il prezzo dei prodotti con distinta base in SAP Business One dai prezzi dei componenti, su tutti i livelli, e aggiorna distinte e listini.
lang: it
prodotto: XEI.BomCosting
stato: approvato
---

# XEI BomCosting per SAP Business One

**Il prezzo dei prodotti con distinta base, calcolato dai componenti.** Il programma valorizza le distinte base di SAP
Business One su tutti i livelli e aggiorna in SAP solo i prezzi che sono cambiati.

## Descrizione

Quando cambia il prezzo di un componente, il prezzo dei prodotti che lo contengono va ricalcolato distinta per distinta,
livello per livello. Farlo a mano richiede tempo ed è facile dimenticare qualcosa.

XEI BomCosting per SAP Business One lo fa al posto tuo:

- calcola il prezzo di ogni distinta **dal livello più basso al più alto**, con i componenti e il costo standard delle
  risorse;
- prende i prezzi dei componenti dal **listino della distinta**, da un **listino scelto**, dall'**ultimo prezzo
  d'acquisto** o dall'**ultimo prezzo determinato**, con una seconda origine di riserva;
- con la **simulazione** mostra il risultato senza scrivere niente; con l'aggiornamento scrive in SAP **solo le
  differenze**: il prezzo delle righe delle distinte e il prezzo del prodotto nel listino;
- se un componente resta **senza prezzo**, l'aggiornamento non scrive niente finché non lo si conferma;
- ogni esecuzione produce un **documento Excel** con il dettaglio e resta nello **storico**;
- si usa **a mano** oppure parte **da sola** agli orari stabiliti.

XEI BomCosting è in arrivo: per avere informazioni usa il pulsante «Richiedi informazioni».
