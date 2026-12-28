---
title: "How to charge guests from sales channels via typed sales"
document_id: "36000339903_en_us"
slug: "how-to-charge-guests-from-sales-channels-via-typed-sales"
lang: "en-US"
portal: "academy"
category: "reservation-center"
category_id: "36000006129"
category_name: "Central de Reservas"
subcategory: "Ações da Página de Reserva"
subcategory_id: "1b6ea27e72399d9d"
source: "https://academy.stays.net/en/support/solutions/articles/36000339903-how-to-charge-guests-from-sales-channels-via-typed-sales"
updated: "2026-09-21"
created: "2026-01-15"
content_hash: "68a3e124ffb676d8c44444636761338f6ea4bf7d92bbca8743d49f1494ebb0fe"
---

# How to charge guests from sales channels via typed sales

![1.00](https://storage.googleapis.com/knowledge-hub-8987c.firebasestorage.app/images/2d3c2817bcb6c439.webp)

When importing reservations from the Booking, Expedia (Hotel Collects) and Vrbo channels, your system also receives the reservation's card data. This information is in token format, encrypted to protect the data. To receive payments using this format, you need to have Cielo, Mercado Pago or Stripe on your Stays system.

> \[!NOTE]
> For Stripe, your account must **[not be enabled with the 3D Secure protocol](/en/support/solutions/articles/36000187174-how-to-make-the-stripe-channel-able-to-receive-credit-cards-from-europe-)**.

***

Follow the steps below:

1. **[Access the reservation page](/en/support/solutions/articles/36000113189-how-to-access-a-booking-s-page-)**;
2. Scroll down the page and find the \[**Total Amount**] section;
3. Click on the \[**+transaction**] option; 
4. Select the **\[Credit Card]** option and fill out the required information;
5. Confirm to process the transaction.

![1.00](https://storage.googleapis.com/knowledge-hub-8987c.firebasestorage.app/videos/47d7def938930415.mp4)

If the transaction is not authorized, see below the possible actions for each channel:

* **Booking:** **[select the card as invalid](/en/support/solutions/articles/36000112614-how-to-mark-a-credit-card-as-invalid-on-booking-com-)** and wait. The Booking team will send a new card or cancel the reservation;

* **Expedia:** within 72 hours, go to the Expedia extranet and request the cancellation of the reservation;

* **Vrbo:** If the connection is via API, cancel via the Stays reservation page. If not, cancel through the Vrbo portal.
