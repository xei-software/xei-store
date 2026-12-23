---
title: XEI Demandez à l'IA pour SAP Business One – Vos questions sur les données en langage naturel
description: Un assistant IA dans SAP Business One qui répond aux questions sur les données de la société avec du texte, des tableaux et des fichiers Excel, et prépare des modifications et des brouillons à confirmer.
lang: fr
prodotto: XEI.AIAssistant
stato: approvato
---

# XEI Demandez à l'IA pour SAP Business One

**Vos questions sur les données de SAP Business One, posées comme vous parlez.** On écrit une question dans une
fenêtre de SAP Business One et l'assistant lit les données de la société, avec les autorisations de l'utilisateur, puis
répond avec du texte et des tableaux.

## Description

Pour obtenir un chiffre absent des rapports existants, il faut écrire une requête ou la demander à quelqu'un. Avec XEI
Demandez à l'IA, une question suffit, par exemple « Quels sont les 5 clients avec le plus gros chiffre d'affaires
cette année ? » :

- il lit les **documents, les données de base et les tables utilisateur** avec les autorisations SAP de l'utilisateur,
  et calcule totaux, moyennes, regroupements et écarts entre dates, comme les délais moyens de livraison ou de
  paiement ;
- dans les tableaux de la réponse, documents, partenaires et articles ont la **flèche jaune** de SAP : un clic ouvre
  l'objet ;
- il lit les **fichiers PDF, Excel et CSV** joints et crée des **fichiers Excel** ou CSV avec les résultats ;
- il répond aussi aux questions sur **l'utilisation de SAP Business One** et s'appuie sur les manuels et les
  procédures de l'entreprise réunis dans l'**archive des connaissances** ;
- il propose des **modifications des données de base** et des **offres et commandes en brouillon**, qui ne sont
  écrites dans SAP qu'après confirmation de l'utilisateur et seulement si le superutilisateur les a autorisées ;
- l'utilisation a un **plafond mensuel**, que les superutilisateurs répartissent entre groupes d'utilisateurs et
  utilisateurs.

Le service d'intelligence artificielle est fourni par XEI avec le service IA XEI. Les questions et les données lues
pour y répondre ne partent vers le service, qui peut aussi les traiter en dehors de l'Union européenne, qu'après l'activation de la société par un superutilisateur ; les tables et
les champs exclus dans la configuration ne sortent jamais.

## Configuration requise

| | |
|---|---|
| SAP Business One | 10.0 ou ultérieure |
| Base de données | Microsoft SQL Server ou SAP HANA (sur SAP HANA, un test lors de l'installation est conseillé) |
| Système | Microsoft .NET Framework 4.8 sur le poste du client SAP |
| Réseau | accès à internet vers le service IA XEI |
| Langues du programme | italien, anglais, allemand, français, espagnol, turc |
| Installation | Extension Manager de SAP Business One |
| Licence | code de licence XEI |

XEI Demandez à l'IA sera bientôt disponible : pour en savoir plus, utilisez le bouton « Demander des informations ».
