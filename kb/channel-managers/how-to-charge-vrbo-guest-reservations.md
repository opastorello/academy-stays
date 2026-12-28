---
title: "How to charge Vrbo guest reservations"
document_id: "36000166347_en_us"
slug: "how-to-charge-vrbo-guest-reservations"
lang: "en-US"
portal: "academy"
category: "channel-managers"
category_id: "36000006828"
category_name: "Channel Managers"
subcategory: "Vrbo"
subcategory_id: "0bb9a4e443e381b6"
source: "https://academy.stays.net/en/support/solutions/articles/36000166347-how-to-charge-vrbo-guest-reservations"
updated: "2026-02-23"
created: "2026-01-15"
content_hash: "73afd1322c66fc62"
---

# How to charge Vrbo guest reservations

When integrating your listing with Vrbo, you can choose between two options to charge your guests. In the standard model, the **[platform directly charges the service fee](/en/support/solutions/articles/36000166319-what-is-the-vrbo-service-fee-)** to guests during the reservation process, and you will only need to charge your part of the reservation.

### **Credit card payment**

When guests provide credit card details on the Vrbo platform, you should process **[typed sales](/en/support/solutions/articles/36000028316-how-to-process-typed-sales-via-stays)** on your Stays reservation page.

To ensure acceptance of payments in different currencies, it's recommended to use Stripe.

### **Invoice payment**

In this model, Vrbo does not send guests' card details but displays the charging information you set for them. Thus, you can set up invoice payment in **[Channel Managers Dashboard > Vrbo > Reservation > Accepted payment methods]**, then go to **[Invoice > + Add instruction]**. To make the charging easy, we recommend **[generating payment links](/en/support/solutions/articles/36000002320-how-to-generate-payment-links-for-guests)** using platforms like **[PayPal](/en/support/solutions/articles/36000102927-faq-how-the-integration-with-paypal-works)** or **[PayU](/en/support/solutions/articles/36000304592-faq-how-does-the-integration-between-stays-net-and-payu-work-)**.

![](https://storage.googleapis.com/knowledge-hub-8987c.firebasestorage.app/images/f697fe986961cb22.webp)

> [!INFO]
> Remember that in both models, it is possible to initiate the cancellation of the reservation directly through Stays, as long as it is within **[Vrbo's policies](/en/support/solutions/articles/36000166198-how-to-cancel-vrbo-reservations-via-stays-net-panel-)**.
