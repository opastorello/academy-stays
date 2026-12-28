---
title: "How is the expiration date of Boleto Bancários issued via Stays defined?"
document_id: "36000237804_en_us"
slug: "como-a-data-de-validade-dos-boletos-emitidos-via-stays-e-definida"
lang: "en-US"
portal: "academy"
category: "payment-channels"
category_id: "36000006123"
category_name: "Canais de Pagamento"
subcategory: "Boletos"
subcategory_id: "0255ce4383aa244c"
source: "https://academy.stays.net/pt-BR/support/solutions/articles/36000237804-como-a-data-de-validade-dos-boletos-emitidos-via-stays-%C3%A9-definida-"
updated: "2026-09-21"
created: "2026-01-15"
content_hash: "2e5510ce7a53c056feaad1647e059ae4859e1b91655fba212aeef836d7f29090"
---

# How is the expiration date of Boleto Bancários issued via Stays defined?

![1.00](https://storage.googleapis.com/knowledge-hub-8987c.firebasestorage.app/images/9a4bc20e539f27e0.png)

Before proceeding with reading this article, it is important that you know at least one of the concepts below:

* **How to set up Cielo in Stays?;**\
  **[Learn more.](/pt-BR/support/solutions/articles/36000029185-como-ativar-cielo-na-stays)**

* **How to set up Stone (formerly Pagar.me) in Stays?**\
  **[Learn more.](/pt-BR/support/solutions/articles/36000127710-como-ativar-pagar-me-na-stays)**

***

The expiration date of Boleto Bancários issued in Stays is defined by the \[Expirar boleto] field:

![1.00](https://storage.googleapis.com/knowledge-hub-8987c.firebasestorage.app/images/442f1c95aaae053d.png)

You can set the default number of days, and the Boleto will always count these days to generate the document's expiration date.

> \[!NOTE]
> **Example: If you enter 5 days in the field, it means that a user who issues a Boleto on the 1st will have a document valid until the 6th.**

Due to technical issues with integration with partner Channels, it is not possible to freely edit the expiration date of a specific Boleto from Stays screens.
