---
title: XEI.ItemGenerator – Configuratore di codici articolo
description: Crea in SAP Business One articoli con codice, descrizioni, dati, prezzo e distinta base composti da regole che definisci tu.
lang: it
prodotto: XEI.ItemGenerator
versione: 1.6.2
stato: approvato
---

# XEI.ItemGenerator

**Configuratore di codici articolo per SAP Business One.** Scegli le caratteristiche
del prodotto e l'add-on crea l'articolo in anagrafica con codice, descrizioni, dati,
prezzo e distinta base già compilati.

## Descrizione

Chi vende prodotti in molte combinazioni (misure, finiture, colori, accessori)
perde tempo a creare a mano un articolo per ogni combinazione e rischia codici e
descrizioni diversi per lo stesso prodotto.

Con XEI.ItemGenerator definisci una volta le regole e l'add-on compone gli articoli:

- il **codice** nasce dai valori scelti livello per livello (per esempio
  `PE` Pensile → `MU` a muro → `070` altezza 70 cm = `PEMU070`), più un progressivo
  che distingue le varianti;
- le **varianti** (per esempio colore o finitura) hanno le loro opzioni, che possono
  essere ereditate dai livelli precedenti;
- **descrizioni, gruppi, unità di misura, proprietà, misure, peso e prezzo**
  dell'articolo si ricavano dai valori e dalle opzioni scelte;
- la **distinta base** si compone con i componenti di ogni valore e opzione.

Se una combinazione esiste già, l'add-on trova l'articolo esistente invece di
crearne un doppione.

## Requisiti

| | |
|---|---|
| SAP Business One | 10.0 o successive |
| Database | Microsoft SQL Server o SAP HANA (su SAP HANA si consiglia una prova durante l'installazione) |
| Lingue del programma | italiano, inglese, tedesco, francese, spagnolo, turco |
| Sistema | Microsoft .NET Framework 4.8 sul PC del client SAP |
| Installazione | Extension Manager di SAP Business One |
| Licenza | codice di licenza XEI, da inserire nel menu **Licenza** dell'add-on (prova gratuita 30 giorni) |
