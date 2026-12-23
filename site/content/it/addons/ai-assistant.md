---
title: XEI Chiedi alla AI per SAP Business One – Domande sui dati in linguaggio naturale
description: Un assistente AI dentro SAP Business One che risponde alle domande sui dati della società con testo, tabelle e file Excel, e prepara modifiche e bozze da confermare.
lang: it
prodotto: XEI.AIAssistant
stato: approvato
---

# XEI Chiedi alla AI per SAP Business One

**Le domande sui dati di SAP Business One, scritte come si parla.** Si scrive una domanda in una finestra dentro SAP
Business One e l'assistente legge i dati della società, con i permessi dell'utente, e risponde con testo e tabelle.

## Descrizione

Per avere un dato che non sta in un report pronto bisogna scrivere una query o chiederla a qualcuno. Con XEI Chiedi
alla AI basta una domanda, per esempio «Quali sono i 5 clienti con più fatturato quest'anno?»:

- legge **documenti, anagrafiche e tabelle utente** con i permessi SAP dell'utente, e fa totali, medie,
  raggruppamenti e calcoli tra date, come i tempi medi di consegna o di pagamento;
- nelle tabelle della risposta documenti, partner e articoli hanno la **freccia gialla** di SAP: un clic apre
  l'oggetto;
- legge i **file PDF, Excel e CSV** allegati e crea **file Excel** o CSV con i risultati;
- risponde anche a domande su **come si usa SAP Business One** e usa i manuali e le procedure dell'azienda raccolti
  nell'**archivio della conoscenza**;
- propone **modifiche alle anagrafiche** e **offerte e ordini in bozza**, che si scrivono in SAP solo dopo la conferma
  dell'utente e solo se il superuser li ha abilitati;
- l'uso ha un **tetto mensile**, che i superuser ripartiscono tra gruppi di utenti e singoli utenti.

Il servizio di intelligenza artificiale lo fornisce XEI con il servizio AI XEI. Le domande e i dati letti per
rispondere vanno al servizio, che può elaborarli anche fuori dall'Unione europea, solo dopo che un superuser ha
abilitato la società; le tabelle e i campi esclusi in configurazione non escono mai.

## Requisiti

| | |
|---|---|
| SAP Business One | 10.0 o successive |
| Database | Microsoft SQL Server o SAP HANA (su SAP HANA si consiglia una prova durante l'installazione) |
| Sistema | Microsoft .NET Framework 4.8 sul PC del client SAP |
| Rete | accesso a internet verso il servizio AI XEI |
| Lingue del programma | italiano, inglese, tedesco, francese, spagnolo, turco |
| Installazione | Extension Manager di SAP Business One |
| Licenza | codice di licenza XEI |

XEI Chiedi alla AI è in arrivo: per avere informazioni usa il pulsante «Richiedi informazioni».
