---
title: "How the minimum of nights behave on sales channels"
document_id: "36000198079_en_us"
slug: "how-the-minimum-of-nights-behave-on-sales-channels"
lang: "en-US"
portal: "academy"
category: "pricing"
category_id: "36000006127"
category_name: "Precificação"
subcategory: "Planos Tarifários e Mínimo de Noites"
subcategory_id: "e61a6c22b1042ba1"
source: "https://academy.stays.net/en/support/solutions/articles/36000198079-how-the-minimum-of-nights-behave-on-sales-channels"
updated: "2026-02-23"
created: "2026-01-15"
content_hash: "f6f430e619379396"
---

# How the minimum of nights behave on sales channels

Stays informs the minimum number of nights per day and the daily rate, but each portal is responsible for the result presented to the guest. See the most common behaviors:

### **1\. The restriction of the minimum of nights only applies at check-in**

| **Model** | **Example** | **Behavior** |
| --- | --- | --- |
| In this model, what will make the reservation to be accepted or not is **the minimum of nights registered at check-in**.  <br>It is the most common used on sales channel, as Airbnb and Expedia, for example. | ![](https://storage.googleapis.com/knowledge-hub-8987c.firebasestorage.app/images/b2e6825b9d9eeafa.webp) | In the example beside, the minimum stay on 11/29 is 3 nights. In this case, the guest that searches for a listing to leave from 12/02 onwards will be able to make the reservation normally, as it complies with the restriction of 3 minimum nights, even if on the other days the restriction is for a greater number of nights. |

  

> [!NOTE]
> To avoid check-in in some specific day because of your minimum of nights registered, **[use the \[Restrictions\] tool on your calendar](/en/support/solutions/articles/36000001250-how-to-configure-in-out-restrictions-by-lodging-)**.

### **2\. The restriction with greater number of nights is the basis for the search result**

| **Model** | **Example** | **Behavior** |
| --- | --- | --- |
| In this model, when receiving a search, the sales channel will verify all the minimum of nights of the period and **will use the greater number of minimum nights as basis to receive or not the reservation**.  <br>For now, the only channel compatible with this behavior is Booking.com. | ![](https://storage.googleapis.com/knowledge-hub-8987c.firebasestorage.app/images/156365b71543ac52.webp) | In the example beside, a search for reservation between 11/29 and 12/02 would not be possible, because, in the period, there is a policy with number of minimum nights equal to 7. |

  

> [!INFO]
> For the **[basic pricing setup,](/en/support/solutions/articles/36000177380-how-to-define-the-rate-plans-in-the-basic-pricing-setup-)** we recommend registering your rate structures with the maximum of possible lines and only leave the price blank when the minimum of night does not apply to the desired period. In the **[advanced pricing configuration](/en/support/solutions/articles/36000241069-how-to-set-up-price-automation-rules-)**, just work with the creation of \[Events\] throughout your rate calendar.
