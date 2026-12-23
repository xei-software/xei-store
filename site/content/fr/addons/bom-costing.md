---
title: XEI BomCosting pour SAP Business One – Valorisation des nomenclatures
description: Calcule dans SAP Business One le prix des produits avec nomenclature à partir des prix des composants, sur tous les niveaux, et met à jour nomenclatures et listes de prix.
lang: fr
prodotto: XEI.BomCosting
stato: approvato
---

# XEI BomCosting pour SAP Business One

**Le prix des produits avec nomenclature, calculé à partir des composants.** Le programme valorise les nomenclatures de
SAP Business One sur tous les niveaux et met à jour dans SAP uniquement les prix qui ont changé.

## Description

Quand le prix d'un composant change, le prix des produits qui le contiennent doit être recalculé nomenclature par
nomenclature, niveau par niveau. À la main, cela prend du temps et il est facile d'oublier quelque chose.

XEI BomCosting pour SAP Business One le fait à votre place :

- il calcule le prix de chaque nomenclature **du niveau le plus bas au plus haut**, avec les composants et le coût
  standard des ressources ;
- il prend les prix des composants dans la **liste de prix de la nomenclature**, dans une **liste de prix choisie**, dans
  le **dernier prix d'achat** ou dans le **dernier prix évalué**, avec une deuxième source de secours ;
- la **simulation** montre le résultat sans rien écrire ; la mise à jour écrit dans SAP **uniquement les différences** :
  le prix des lignes des nomenclatures et le prix du produit dans la liste de prix ;
- si un composant reste **sans prix**, la mise à jour n'écrit rien tant que vous ne l'avez pas confirmé ;
- chaque exécution produit un **document Excel** avec le détail et reste dans l'**historique** ;
- il s'utilise **à la main** ou démarre **tout seul** aux horaires fixés.

XEI BomCosting sera bientôt disponible : pour en savoir plus, utilisez le bouton « Demander des informations ».
