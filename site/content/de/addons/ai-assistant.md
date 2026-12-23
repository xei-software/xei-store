---
title: XEI Frag die KI für SAP Business One – Fragen zu Ihren Daten in natürlicher Sprache
description: Ein KI-Assistent in SAP Business One, der Fragen zu den Firmendaten mit Text, Tabellen und Excel-Dateien beantwortet und Änderungen und Entwürfe zur Bestätigung vorbereitet.
lang: de
prodotto: XEI.AIAssistant
stato: approvato
---

# XEI Frag die KI für SAP Business One

**Fragen zu den Daten in SAP Business One, so gestellt, wie man spricht.** Man schreibt eine Frage in ein Fenster in
SAP Business One, und der Assistent liest die Firmendaten mit den Berechtigungen des Benutzers und antwortet mit Text
und Tabellen.

## Beschreibung

Wer eine Zahl braucht, die in keinem fertigen Bericht steht, muss eine Abfrage schreiben oder jemanden darum bitten.
Mit XEI Frag die KI genügt eine Frage, zum Beispiel „Welche 5 Kunden haben dieses Jahr den höchsten Umsatz?“:

- der Assistent liest **Belege, Stammdaten und Benutzertabellen** mit den SAP-Berechtigungen des Benutzers und
  berechnet Summen, Durchschnitte, Gruppierungen und Zeitspannen zwischen Datumsangaben, etwa die durchschnittliche
  Liefer- oder Zahlungsdauer;
- in den Tabellen der Antwort haben Belege, Geschäftspartner und Artikel den **gelben Pfeil** von SAP: ein Klick
  öffnet das Objekt;
- er liest angehängte **PDF-, Excel- und CSV-Dateien** und erstellt **Excel**- oder CSV-Dateien mit den Ergebnissen;
- er beantwortet auch Fragen zur **Bedienung von SAP Business One** und nutzt die Handbücher und Abläufe des
  Unternehmens aus dem **Wissensarchiv**;
- er schlägt **Änderungen an Stammdaten** sowie **Angebote und Aufträge als Entwurf** vor; sie werden erst nach der
  Bestätigung des Benutzers in SAP geschrieben und nur, wenn der Superuser sie freigegeben hat;
- die Nutzung hat eine **monatliche Obergrenze**, die die Superuser auf Benutzergruppen und einzelne Benutzer
  verteilen.

Den KI-Dienst stellt XEI mit dem XEI-KI-Dienst bereit. Die Fragen und die dafür gelesenen Daten gehen erst an den
Dienst, der sie auch außerhalb der Europäischen Union verarbeiten kann, wenn ein Superuser die Firma freigegeben hat; in der Konfiguration ausgeschlossene Tabellen und Felder
verlassen das System nie.

## Anforderungen

| | |
|---|---|
| SAP Business One | 10.0 oder höher |
| Datenbank | Microsoft SQL Server oder SAP HANA (bei SAP HANA wird ein Test bei der Installation empfohlen) |
| System | Microsoft .NET Framework 4.8 auf dem PC des SAP-Clients |
| Netzwerk | Internetzugang zum XEI-KI-Dienst |
| Programmsprachen | Italienisch, Englisch, Deutsch, Französisch, Spanisch, Türkisch |
| Installation | Extension Manager von SAP Business One |
| Lizenz | XEI-Lizenzcode |

XEI Frag die KI ist demnächst verfügbar: Für Informationen nutzen Sie die Schaltfläche „Informationen anfordern“.
