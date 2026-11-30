---
title: XEI.ContoLavoro – Lohnfertigung
description: Verwaltet in SAP Business One die an Lohnfertiger vergebenen Bearbeitungen, vom Auftrag und dem Versand der Komponenten bis zur Rücklieferung des Fertigprodukts.
lang: de
prodotto: XEI.ContoLavoro
versione: 1.3.0
stato: approvato
---

# XEI.ContoLavoro

**Lohnfertigung in SAP Business One.** Ein Lohnfertigungsauftrag für jede Bearbeitung hält die Bestellung beim
Lohnfertiger, die versendeten Komponenten, die Rücklieferungen und den Eingang des Fertigprodukts zusammen, mit einem
stets aktuellen Stand.

## Beschreibung

Lohnfertigung von Hand zu verfolgen heißt, Bestellungen, Umlagerungen und Wareneingänge abgestimmt zu halten und
jederzeit zu wissen, was sich bei jedem Lohnfertiger befindet. Mit XEI.ContoLavoro übernimmt das SAP Business One:

- für jede Bearbeitung wird ein **Lohnfertigungsauftrag** mit den herzustellenden Produkten und ihrer Stückliste
  angelegt: zu versendende Komponenten und zu bezahlende Bearbeitungen;
- die **Bestellung beim Lohnfertiger** entsteht aus dem Lohnfertigungsauftrag und bleibt bei jeder Änderung
  abgestimmt;
- die **Komponenten** werden an das Lager des Lohnfertigers gesendet, mit Rücklieferungen und Ausschuss;
- der **Eingang** bucht in einem einzigen Vorgang den Zugang des Produkts und der Bearbeitungen und den Abgang der
  verbrauchten Komponenten;
- der Lohnfertigungsauftrag zeigt jederzeit, was versendet, was verbraucht wurde, was beim Lohnfertiger verbleibt und
  was fehlt, und schließt sich von selbst, wenn er erledigt ist.

## Voraussetzungen

| | |
|---|---|
| SAP Business One | 10.0 oder höher |
| Datenbank | Microsoft SQL Server oder SAP HANA (bei SAP HANA wird ein Test bei der Installation empfohlen) |
| Programmsprachen | Italienisch, Englisch, Deutsch, Französisch, Spanisch, Türkisch |
| System | Microsoft .NET Framework 4.8 auf dem PC des SAP-Clients |
| Installation | Extension Manager von SAP Business One |
| Lizenz | XEI-Lizenzcode, einzugeben im Menü **Licenza** (Lizenz) (30 Tage kostenlos testen) |
