---
title: XEI.ItemGenerator – Item Code Configurator
description: Create items in SAP Business One with code, descriptions, data, price and bill of materials built from rules you define.
lang: en
prodotto: XEI.ItemGenerator
versione: 1.6.2
stato: approvato
---

# XEI.ItemGenerator

**Item code configurator for SAP Business One.** Choose the product's characteristics
and the add-on creates the item in Item Master Data with code, descriptions, data,
price and bill of materials already filled in.

## Description

Companies that sell products in many combinations (sizes, finishes, colors,
accessories) waste time creating one item per combination by hand and risk different
codes and descriptions for the same product.

With XEI.ItemGenerator you define the rules once and the add-on builds the items:

- the **code** is made of the values chosen level by level (for example
  `PE` wall cabinet → `MU` wall-mounted → `070` height 70 cm = `PEMU070`), plus a
  sequence number that tells the variants apart;
- **variants** (for example color or finish) have their own options, which can be
  inherited from the previous levels;
- the item's **descriptions, groups, units of measure, properties, dimensions, weight
  and price** are derived from the chosen values and options;
- the **bill of materials** is built from the components of each value and option.

If a combination already exists, the add-on finds the existing item instead of
creating a duplicate.

## Requirements

| | |
|---|---|
| SAP Business One | 10.0 or later |
| Database | Microsoft SQL Server or SAP HANA (on SAP HANA, a test during installation is recommended) |
| Program languages | Italian, English, German, French, Spanish, Turkish |
| System | Microsoft .NET Framework 4.8 on the SAP client PC |
| Installation | SAP Business One Extension Manager |
| License | XEI license code, entered in the add-on's **License** menu (30-day free trial) |
