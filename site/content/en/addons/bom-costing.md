---
title: XEI BomCosting for SAP Business One – Bill of materials costing
description: Calculates the price of products with a bill of materials in SAP Business One from the prices of their components, on all levels, and updates bills of materials and price lists.
lang: en
prodotto: XEI.BomCosting
stato: approvato
---

# XEI BomCosting for SAP Business One

**The price of products with a bill of materials, calculated from their components.** The program costs the bills of
materials of SAP Business One on all levels and updates in SAP only the prices that have changed.

## Description

When the price of a component changes, the price of the products that contain it has to be recalculated bill by bill,
level by level. Doing it by hand takes time and it is easy to miss something.

XEI BomCosting for SAP Business One does it for you:

- it calculates the price of every bill of materials **from the lowest level to the highest**, with the components and
  the standard cost of the resources;
- it takes the component prices from the **price list of the bill of materials**, from a **chosen price list**, from the
  **last purchase price** or from the **last evaluated price**, with a second fallback source;
- the **simulation** shows the result without writing anything; the update writes to SAP **only the differences**: the
  price of the bill of materials lines and the price of the product in the price list;
- if a component is left **without a price**, the update writes nothing until you confirm it;
- every run produces an **Excel document** with the details and is kept in the **history**;
- it runs **by hand** or **on its own** at the set times.

XEI BomCosting is coming soon: for information, use the "Request information" button.
