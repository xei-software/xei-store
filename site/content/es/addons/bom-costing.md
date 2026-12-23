---
title: XEI BomCosting para SAP Business One – Valoración de las listas de materiales
description: Calcula en SAP Business One el precio de los productos con lista de materiales a partir de los precios de los componentes, en todos los niveles, y actualiza listas de materiales y listas de precios.
lang: es
prodotto: XEI.BomCosting
stato: approvato
---

# XEI BomCosting para SAP Business One

**El precio de los productos con lista de materiales, calculado a partir de los componentes.** El programa valora las
listas de materiales de SAP Business One en todos los niveles y actualiza en SAP solo los precios que han cambiado.

## Descripción

Cuando cambia el precio de un componente, el precio de los productos que lo contienen debe recalcularse lista por lista,
nivel por nivel. Hacerlo a mano lleva tiempo y es fácil olvidar algo.

XEI BomCosting para SAP Business One lo hace por usted:

- calcula el precio de cada lista de materiales **del nivel más bajo al más alto**, con los componentes y el coste
  estándar de los recursos;
- toma los precios de los componentes de la **lista de precios de la lista de materiales**, de una **lista de precios
  elegida**, del **último precio de compra** o del **último precio determinado**, con una segunda fuente de reserva;
- la **simulación** muestra el resultado sin escribir nada; la actualización escribe en SAP **solo las diferencias**: el
  precio de las líneas de las listas de materiales y el precio del producto en la lista de precios;
- si un componente queda **sin precio**, la actualización no escribe nada hasta que usted lo confirme;
- cada ejecución genera un **documento Excel** con el detalle y queda en el **historial**;
- se usa **a mano** o se inicia **sola** en los horarios establecidos.

XEI BomCosting estará disponible próximamente: para obtener información, use el botón «Solicitar información».
