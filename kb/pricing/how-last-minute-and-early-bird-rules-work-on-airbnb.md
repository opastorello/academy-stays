---
title: "How last minute and early bird rules work on Airbnb"
document_id: "stays_doc_1795017079319"
slug: "how-last-minute-and-early-bird-rules-work-on-airbnb"
lang: "en-US"
portal: "academy"
category: "pricing"
category_id: "36000006127"
category_name: "Precificação"
subcategory: "Regras de Precificação Dinâmica"
subcategory_id: "36000186093"
source: ""
updated: "2026-11-19"
created: "2026-11-18"
content_hash: "df79aa50cb879e685480311af6290661ae6c26929a5787d84f1ea79e924e06cd"
---

# How last minute and early bird rules work on Airbnb

Last minute and early bird discounts change the price based on how far in advance the reservation is made. The result on Airbnb depends on two things: the pricing model you use in Stays and the other discounts set up for the listing.

That's why a reservation within the period you set doesn't always get that discount.

### **Which pricing model you use**

Stays has two pricing models. Both let you change the price based on how far in advance the reservation is made, but they work differently:

* **Pricing per night:** you set up last minute and early bird in their own fields. Stays sends these discounts to Airbnb, and they only apply to that channel.

* **Pricing per period:** last minute and early bird rules change the nightly rate inside Stays. Stays sends Airbnb the price already calculated, without any last minute or early bird discount.

To check which model you use, go to **\[Settings]** > **\[General settings]** > **\[Pricing]**. Under **\[What is your pricing model?]**, the selected option is **\[Pricing per night]** or **\[Pricing per period]**.

### **How to set up last minute and early bird in the per night model**

1. Go to **\[Settings]** > **\[General settings]** > **\[Pricing]**.
2. In the **\[Dynamic pricing rules]** section, under **\[Enable discount for reservations in advance (early bird) on Airbnb?]**, select **\[Yes]**.
3. Under **\[What is the discount for reservations in advance (early bird)?]**, enter the discount percentage.
4. Under **\[From how many days do you consider as in advance?]**, enter the number of days. Use a multiple of 28 or 30.
5. Under **\[Activate last minute discount on Airbnb?]**, select **\[Yes]**.
6. Under **\[What is the discount for your last minute reservations?]**, enter the discount percentage.
7. Under **\[What is your last minute period?]**, enter the number of days.
8. Save your changes.

> \[!NOTE]
> **These discounts only apply to Airbnb.** Other channels keep getting the regular price. You also can't send a price increase to Airbnb with these rules, only a discount.

To use different values for one listing, open the listing page and go to **\[Finance]** > **\[General pricing settings]**. In the **\[Dynamic pricing rules]** section, select **\[Individual]**. To see the account's general settings, click **\[Preview]**.

### **How Airbnb applies last minute and early bird**

Both discounts use how far in advance the reservation is made as a reference:

* **Last minute:** gives a discount when check-in is close to the date the guest makes the reservation. The period always starts on the current day. For example, with 3 days, searches made today for check-ins in the next 3 days get the discount.

* **Early bird:** gives a discount when the reservation is made as far in advance of check-in as you set.

Once they reach Airbnb, these discounts become part of the listing's pricing rules on the channel and interact with the other discounts it already has.

### **Which discount applies when a reservation qualifies for more than one**

Airbnb doesn't add up the length of stay discount, early bird and last minute. When a reservation qualifies for more than one, only one applies, in this order of priority:

1. Length of stay discount
2. Early bird
3. Last minute

The length of stay discount comes from what you set up under **\[Length of stay discount]** or **\[Common rate plans]**.

Here's an example with this setup:

* last minute of 10% for check-ins in the next 10 days;

* base rate plan with a minimum of 1 night;

* additional rate plan with a minimum of 5 nights and 10% off the base price.

For a search within the last minute period:

* **1 to 4 nights:** Airbnb applies last minute, because the reservation doesn't reach the minimum nights of the additional plan yet.

* **5 nights or more:** the reservation now qualifies for the 5-night plan, and Airbnb applies the length of stay discount. Last minute no longer applies.

This happens because of the way the rate plan reaches Airbnb. If the base rate is 100 and the 5-night plan is 90, Airbnb reads the 10% difference as a length of stay discount. When the reservation reaches that number of nights, that discount takes priority over last minute.

### **Discounts on the condition line**

A discount applied on the condition line, such as a promotion, is already included in the rate sent to Airbnb. That's why it can add up with last minute or early bird.

For example, if the base rate is 100 and the condition line has a 10% discount, Airbnb gets 90. If the reservation also qualifies for a 20% last minute discount, Airbnb can apply it on top of 90, and the rate ends up at 72.

### **When the strikethrough price shows on Airbnb**

Airbnb only shows the strikethrough price to the guest when the discounted price is at least 10% below the median of the listing's prices in the previous 60 days. For example, if the median was 100, the strikethrough price only shows if the discounted price is 90 or less.

This is an Airbnb rule. When the discount is smaller, the guest pays the discounted price but doesn't see the strikethrough price.

### **In the per period model, it works differently**

In the pricing per period model, the last minute or early bird rule changes the nightly rate inside Stays. For a last minute rule to start on the current day, set the number of days from today to 0.

> \[!WARNING]
> **Attention:** the strategy is similar, but it works differently. In the per period model, Stays doesn't send last minute or early bird to Airbnb, only the price already calculated. That's why the order of priority in this article doesn't apply to that model.

Want to set up last minute and early bird rules in the per period model? **[Learn more.](/en-US/support/solutions/articles/36000022547_en_us-how-do-i-set-actions-for-last-minute-and-in-advance-reservations-in-listings-on-the-settings-per-peri)**

### **The discount didn't show. What should I check?**

Before treating it as an error, check in this order:

1. Which pricing model the listing uses.
2. How last minute or early bird was set up: account-wide or individually for the listing.
3. In the per night model, whether the reservation also qualifies for a length of stay discount, which takes priority.
4. Whether the discount is at least 10% below the median of the last 60 days, which is when Airbnb shows the strikethrough price.
5. In the per period model, how the nightly rate was built and which pricing rules are active in Stays.
