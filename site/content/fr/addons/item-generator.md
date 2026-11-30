---
title: XEI.ItemGenerator – Configurateur de codes article
description: Créez dans SAP Business One des articles avec code, descriptions, données, prix et nomenclature composés selon vos propres règles.
lang: fr
prodotto: XEI.ItemGenerator
versione: 1.6.2
stato: approvato
---

# XEI.ItemGenerator

**Configurateur de codes article pour SAP Business One.** Choisissez les
caractéristiques du produit et l'add-on crée l'article dans les données article avec
code, descriptions, données, prix et nomenclature déjà renseignés.

## Description

Les entreprises qui vendent des produits en de nombreuses combinaisons (dimensions,
finitions, couleurs, accessoires) perdent du temps à créer à la main un article par
combinaison et risquent d'avoir des codes et des descriptions différents pour un même
produit.

Avec XEI.ItemGenerator, vous définissez les règles une seule fois et l'add-on compose
les articles :

- le **code** naît des valeurs choisies niveau par niveau (par exemple
  `PE` élément haut → `MU` mural → `070` hauteur 70 cm = `PEMU070`), plus un numéro
  séquentiel qui distingue les variantes ;
- les **variantes** (par exemple couleur ou finition) ont leurs options, qui peuvent
  être héritées des niveaux précédents ;
- **descriptions, groupes, unités de mesure, propriétés, dimensions, poids et prix**
  de l'article sont déduits des valeurs et des options choisies ;
- la **nomenclature** est composée avec les composants de chaque valeur et option.

Si une combinaison existe déjà, l'add-on retrouve l'article existant au lieu d'en créer
un doublon.

## Configuration requise

| | |
|---|---|
| SAP Business One | 10.0 ou ultérieure |
| Base de données | Microsoft SQL Server ou SAP HANA (sur SAP HANA, un test lors de l'installation est conseillé) |
| Langues du programme | italien, anglais, allemand, français, espagnol, turc |
| Système | Microsoft .NET Framework 4.8 sur le poste du client SAP |
| Installation | Extension Manager de SAP Business One |
| Licence | code de licence XEI, à saisir dans le menu **Licence** de l'add-on (essai gratuit de 30 jours) |
