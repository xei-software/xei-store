---
title: XEI Pregunta a la IA para SAP Business One – Preguntas sobre sus datos en lenguaje natural
description: Un asistente de IA dentro de SAP Business One que responde a preguntas sobre los datos de la sociedad con texto, tablas y archivos Excel, y prepara cambios y borradores para confirmar.
lang: es
prodotto: XEI.AIAssistant
stato: approvato
---

# XEI Pregunta a la IA para SAP Business One

**Las preguntas sobre los datos de SAP Business One, escritas como se habla.** Se escribe una pregunta en una ventana
dentro de SAP Business One y el asistente lee los datos de la sociedad, con los permisos del usuario, y responde con
texto y tablas.

## Descripción

Para obtener un dato que no está en un informe ya hecho hay que escribir una consulta o pedírsela a alguien. Con XEI
Pregunta a la IA basta una pregunta, por ejemplo «¿Cuáles son los 5 clientes con más facturación este año?»:

- lee **documentos, datos maestros y tablas de usuario** con los permisos de SAP del usuario, y calcula totales,
  medias, agrupaciones y cálculos entre fechas, como los plazos medios de entrega o de pago;
- en las tablas de la respuesta, documentos, interlocutores comerciales y artículos tienen la **flecha amarilla** de
  SAP: un clic abre el objeto;
- lee los **archivos PDF, Excel y CSV** adjuntos y crea **archivos Excel** o CSV con los resultados;
- responde también a preguntas sobre **cómo se usa SAP Business One** y utiliza los manuales y procedimientos de la
  empresa reunidos en el **archivo de conocimiento**;
- propone **cambios en los datos maestros** y **ofertas y pedidos en borrador**, que se escriben en SAP solo después de
  la confirmación del usuario y solo si el superusuario los ha habilitado;
- el uso tiene un **límite mensual**, que los superusuarios reparten entre grupos de usuarios y usuarios individuales.

El servicio de inteligencia artificial lo proporciona XEI con el servicio de IA XEI. Las preguntas y los datos leídos
para responder se envían al servicio, que también puede procesarlos fuera de la Unión Europea, solo después de que un superusuario haya habilitado la sociedad; las tablas y los
campos excluidos en la configuración no salen nunca.

## Requisitos

| | |
|---|---|
| SAP Business One | 10.0 o posterior |
| Base de datos | Microsoft SQL Server o SAP HANA (en SAP HANA se recomienda una prueba durante la instalación) |
| Sistema | Microsoft .NET Framework 4.8 en el PC del cliente SAP |
| Red | acceso a internet hacia el servicio de IA XEI |
| Idiomas del programa | italiano, inglés, alemán, francés, español, turco |
| Instalación | Extension Manager de SAP Business One |
| Licencia | código de licencia XEI |

XEI Pregunta a la IA estará disponible próximamente: para obtener información, use el botón «Solicitar información».
