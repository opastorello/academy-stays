---
title: "How to set your availability period on Stays"
document_id: "36000109010_en_us"
slug: "como-configurar-o-periodo-de-disponibilidade-na-stays"
lang: "en-US"
portal: "academy"
category: "calendars"
category_id: "36000006126"
category_name: "Calendários"
subcategory: "Restrições de Calendário"
subcategory_id: "70625507937ad2ca"
source: "https://academy.stays.net/pt-BR/support/solutions/articles/36000109010-como-configurar-o-per%C3%ADodo-de-disponibilidade-na-stays"
updated: "2026-04-10"
created: "2026-01-15"
content_hash: "c3d08623c31485ec"
---

# How to set your availability period on Stays

The availability period defines how far in advance a guest can make reservations at your listings. This setting is applied to listings with **[instant reservations](/pt-BR/support/solutions/articles/36000002096-como-definir-a-politica-de-reservas-instantaneas-em-vendas-via-site-e-outros-canais)** and helps prevent reservations too far in advance, both on the website and on the sales channels.

\[!INFO]**Important:** In Stays, the availability period is always global or per listing, never per sales channel.

### **What is the availability period**

The availability period corresponds to the maximum amount of advance notice with which a reservation can be made.\
Currently, the maximum limit allowed is **18 months or 547 days**.

This setting is used as a basis for:

* Limit future reservations

* Validate if the price setup is complete

* Correctly send availability to connected channels

### **How to set the default availability period**

To configure the system's default period:

1. Go to **\[Settings > Reservations > Duration]**.

2. Locate the **\[Availability period]** section.

3. Set how far in the future reservations can be made.

4. Choose whether to configure in months or in a specific number of days.

5. Save the changes.

This setting will now apply as the global template for the platform.

![1.00](https://storage.googleapis.com/knowledge-hub-8987c.firebasestorage.app/images/107a0e49911cc136.webp)

### **How to configure availability period per listing**

If you need to define a different period for a specific listing:

1. Go to the listing's page.
2. Go to **\[Distribution > Reservation settings > Availability period]**
3. Click on **\[Individual]**
4. Define whether the listing will follow:

   * **Global:** uses the default configuration defined in the system.
   * **Individual:** allows you to define a specific number of days or months for this accommodation.
5. Click on **\[Save]** to apply the changes.

![1.00](https://storage.googleapis.com/knowledge-hub-8987c.firebasestorage.app/images/56826bd4a9a0be3f.webp)

### **Important notes:**

* The setting will always be applied to the listing, even if it is linked to a location with multiple listings

* Cloned listings inherit the availability period from the parent listing

### **How this setting works in sales channels**

Here is the most important point to avoid misinterpretations:

**⚠️ It's not possible to configure the availability period for only one sales channel, such as Booking, within Stays.**

The configured availability period:

* Applies to all connected channels

* It is sent equally to the website and sales channels

* Cannot be customized per individual channel

In other words, if you set a period of 6 months, this limitation will be applied to all channels.

If it is necessary to work with different rules on a specific channel, such as limiting availability only on Booking, this adjustment must be made directly on the **channel's own extranet**, respecting the rules and resources available through it.

### **Result on the calendar**

After saving the availability period configuration:

* The information is automatically sent to the connected channels

* Blocks are created in the listings' calendar for dates outside the allowed period

Even with these blocks, **manual reservations** **can still be created** normally by the system.
