---
title: "FAQ | What is credit card tokenization?"
document_id: "36000153588_en_us"
slug: "faq-o-que-e-tokenizacao-de-cartoes-de-credito"
lang: "en-US"
portal: "academy"
category: "payment-channels"
category_id: "36000006123"
category_name: "Canais de Pagamento"
subcategory: "Tokenização de Cartões"
subcategory_id: "d84005bbc1778c04"
source: "https://academy.stays.net/pt-BR/support/solutions/articles/36000153588-faq-o-que-%C3%A9-tokenizac%C3%A3o-de-cart%C3%B5es-de-cr%C3%A9dito-"
updated: "2026-08-25"
created: "2026-01-15"
content_hash: "6a32d553553ec372"
---

# FAQ | What is credit card tokenization?

Card tokenization is a feature whereby you securely capture a consumer's card data and keep it in your database, encrypted, to give the guest the option to use the card for future purchases with just one click.
It is a widely used feature in e-commerce to streamline the purchase process without compromising the security of the consumer data.

Below is an example of encrypted card data in the Stays user panel.

![1.00](https://storage.googleapis.com/knowledge-hub-8987c.firebasestorage.app/images/6a387ab961bd00c5.webp)

On your Stays, the tokenization is compatible with the Cielo and Stone (formerly Pagar.me) platforms and the tokenization behavior is different, based on transaction model:

| **Transactions Made by the Guest through the Website**                                                                                                                                                                                         | **Typed Sales**                                                                                                                                                                                                                                 | **Cards Generated via OTAs**                                                                                                                                                                                                                                          |
| ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| After validation of the card data by the payment platform, the card data will be encrypted and kept in your base, like the image above.                                                                                                        | When using **[typed sales](/pt-BR/support/solutions/articles/36000028316-como-processar-vendas-digitadas-pela-stays)** on the Stays reservation page, the card will be automatically tokenized, regardless of whether the card is valid or not. | Upon receiving the guest card data shared with the sales channel, the tokenization will be automatic, as the reserved listing is the one that must process the transaction. **In this case, you will only be able to activate the feature for a compatible channel!** |
| This also happens when **[you choose not to charge the amount on the website and focus only on capturing guest card data](/pt-BR/support/solutions/articles/36000223250-como-capturar-os-cartoes-dos-hospedes-via-site-sem-fazer-cobrancas)**. | For invalid cards, you will need to manually remove them in the guest panel of Stays, in the **\[Payments]** section.                                                                                                                           | For invalid cards, you will need to manually remove them in the guest panel of Stays, in the **\[Payments]** section.                                                                                                                                                 |

***

Check out some important information about the tool below:

* **Is the charge automatic when tokenization is enabled?**

No. When tokenization is enabled, the charge does not happen automatically. The guest enters the card data and sees the payment as approved, but the amount does not reach your account.

&#x20;The card data is kept encrypted and you need to charge the guest manually. If you disable tokenization, the charge becomes automatic again.

\[!WARNING]**Important:** check the payment status on the reservation before check-in. That way you avoid receiving a guest with an outstanding charge.

* **How to enable tokenization in Stays?**

Access the menu **\[Settings > General Settings > Accounting]**. **[Learn more](https://academy.stays.net/pt-BR/support/solutions/articles/36000153592-como-ativar-a-tokenizacao-de-cartoes-de-credito/).**

* **Where to find the tokenized cards?**

The cards are stored on the guest's registration page. Menu **\[Users & Clients > Guests]**, where, when accessing a record, you will see the **\[Payment Information]** section. **[Learn more](https://academy.stays.net/pt-BR/support/solutions/articles/36000153628-como-encontrar-os-cartoes-de-credito-ja-tokenizados/).**
