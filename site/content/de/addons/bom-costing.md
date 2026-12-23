---
title: XEI BomCosting für SAP Business One – Stücklistenkalkulation
description: Berechnet in SAP Business One den Preis von Produkten mit Stückliste aus den Preisen der Komponenten, über alle Ebenen, und aktualisiert Stücklisten und Preislisten.
lang: de
prodotto: XEI.BomCosting
stato: approvato
---

# XEI BomCosting für SAP Business One

**Der Preis von Produkten mit Stückliste, berechnet aus den Komponenten.** Das Programm kalkuliert die Stücklisten von
SAP Business One über alle Ebenen und aktualisiert in SAP nur die Preise, die sich geändert haben.

## Beschreibung

Wenn sich der Preis einer Komponente ändert, muss der Preis der Produkte, die sie enthalten, Stückliste für Stückliste
und Ebene für Ebene neu berechnet werden. Von Hand kostet das Zeit, und leicht wird etwas vergessen.

XEI BomCosting für SAP Business One übernimmt das für Sie:

- es berechnet den Preis jeder Stückliste **von der untersten bis zur obersten Ebene**, mit den Komponenten und den
  Standardkosten der Ressourcen;
- es nimmt die Preise der Komponenten aus der **Preisliste der Stückliste**, aus einer **gewählten Preisliste**, aus dem
  **letzten Einkaufspreis** oder aus dem **letzten ermittelten Preis**, mit einer zweiten Ersatzquelle;
- die **Simulation** zeigt das Ergebnis, ohne etwas zu schreiben; die Aktualisierung schreibt in SAP **nur die
  Unterschiede**: den Preis der Stücklistenzeilen und den Preis des Produkts in der Preisliste;
- bleibt eine Komponente **ohne Preis**, schreibt die Aktualisierung nichts, bis Sie es bestätigen;
- jeder Lauf erzeugt ein **Excel-Dokument** mit allen Details und bleibt in der **Historie**;
- es läuft **von Hand** oder **automatisch** zu festgelegten Zeiten.

XEI BomCosting ist demnächst verfügbar: Für Informationen nutzen Sie die Schaltfläche „Informationen anfordern“.
