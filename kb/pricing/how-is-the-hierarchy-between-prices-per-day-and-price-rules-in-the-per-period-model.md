---
title: "How is the hierarchy between prices per day and price rules in the per period model?"
document_id: "36000231942_en_us"
slug: "how-is-the-hierarchy-between-prices-per-day-and-price-rules-in-the-per-period-model-"
lang: "en-US"
portal: "academy"
category: "pricing"
category_id: "36000006127"
category_name: "Precificação"
subcategory: "Configuração de Preços por Período"
subcategory_id: "9421804188531c2a"
source: "https://academy.stays.net/en/support/solutions/articles/36000231942-how-is-the-hierarchy-between-prices-per-day-and-price-rules-in-the-per-period-model-"
updated: "2026-02-20"
created: "2026-01-15"
content_hash: "d2f500d746ab4e00"
---

# How is the hierarchy between prices per day and price rules in the per period model?

![](https://storage.googleapis.com/knowledge-hub-8987c.firebasestorage.app/images/56e6f1cd4e5a1233.webp)

When using the pricing per period setup model, the idea is that you make most of your rate changes in the Price Rules panel of your listings, so **[applying prices per day in the Calendar](/en/support/solutions/articles/36000181610-how-to-edit-prices-per-day-in-the-pricing-per-period-setup-model-)** would only be in rare cases.

---

### **How will be the prices hierarchy after applying the prices per day in the Calendar?**

As prices per day is the maximum price level in the Stays structure, **they will override the information previously recorded in your Price Rules**, like the image below:

![](https://storage.googleapis.com/knowledge-hub-8987c.firebasestorage.app/images/865be2532a5680ca.webp)

 

> [!INFO]
> If you are using the pricing per day feature a lot, it might be worth migrating your prices to the **per night** model, as there you avoid creating multiple price tiers and the editing of minimum of nights is freer. **[I want to know more...](/en/support/solutions/articles/36000317459--video-how-to-set-prices-in-the-length-of-stay-discount-model-)**

---

### **What happens if I change the Price Rules in a period with prices per day applied?**

To help you detect these cases, in your Price Rules panel, the periods with prices per day will have an indication with **blue background,** as in the example below:

 ![](https://storage.googleapis.com/knowledge-hub-8987c.firebasestorage.app/images/5ccbcb79a3299724.webp)When saving changes in the pricing rule, you will be asked if you want to **Ignore** or **Remove** the prices per day of the period.  
See below a quick explanation of what each option means:

| **Option** | **Explanation** |
| --- | --- |
| **Ignore** | This option will **keep the prices per day in the calendar** and the change will only be applied in periods when there are no prices per day in the calendar. |
| **Remove** | This option will make the **prices per day be removed from the calendar,** and with that the values recorded in the Price Rule will be active on the calendar. |

---

Now that you already know how the relationship between prices per day and price rules in the per period setup model works, how about checking out other related subjects?

| [**<< CREATE PRICE RULES**](/en/support/solutions/articles/36000106709-how-to-create-a-season-for-prices-per-period-model-) | [**PRICES HIERARCHY >>**](/en/support/solutions/articles/36000263570-how-is-the-hierarchy-of-rate-levels-of-stays-) |
| :---: | :---: |
