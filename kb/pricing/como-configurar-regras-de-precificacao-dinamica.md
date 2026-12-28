---
title: "How to Set Up Dynamic Pricing Rules"
document_id: "stays_doc_1781277098513_en_us"
slug: "como-configurar-regras-de-precificacao-dinamica"
lang: "en-US"
portal: "academy"
category: "pricing"
category_id: "36000006127"
category_name: "Precificação"
subcategory: "Regras de Precificação Dinâmica"
subcategory_id: "36000186093"
source: ""
updated: "2026-06-16"
created: "2026-06-12"
content_hash: "1b4ed1092707c1de"
---

# How to Set Up Dynamic Pricing Rules

Automate your pricing strategy based on occupancy and listing availability, without needing to perform manual updates.

### **What are dynamic pricing rules?**

Dynamic Pricing Rules are a Stays Revenue Management tool that allows you to automatically adjust listing prices based on conditions defined by you.

Instead of relying on external tools, you can create pricing rules directly on the platform.

### **How to activate the app**

Before using the feature, it is necessary to activate it in the App Center.

1. Go to **\[App Center > Others > Dynamic Pricing]**.
2. Click on **\[Active]**.
3. After activation, access the tool at: **(your website)/i/dynamic-pricing/rules**

   * E.g.: teste.Stays.net/i/dynamic-pricing/rules

> The feature can also be accessed through the **\[Catalog]** section in the main menu.

### **Key Concepts**

#### **Rules**

A rule tells the system when and how prices should be adjusted.

Each rule has:

* A name for identification;

* An **IF** condition based on the occupancy rate;

  * Available operators: **Greater than** or **Less than**;

  * The value must be entered as a percentage (e.g., 70%).

* An optional **AND** condition based on days until arrival;

  * Available operators: **Less than** or **Greater than**;

  * The value must be entered in whole days (e.g., 15).

* An action to increase or decrease the price by a percentage.

![1.00](https://storage.googleapis.com/knowledge-hub-8987c.firebasestorage.app/images/375eca1d82f1dd0c.webp)

> **Example: IF** Occupancy > 70% **AND** Days until arrival < 15 → **Increase price by 20%**
>
> This rule increases the price by 20% when more than 70% of the calendar is booked and check-in is within the next 15 days.

### **Rules Priority**

When there are multiple active rules, the system follows the list's priority order.

The rule positioned at the top has the highest priority. If its conditions are not met, the system automatically checks the next rule in the list.

You can change the priority by dragging and repositioning the rules.

### **Pricing Limits**

Pricing limits prevent excessive variations in listing prices.

You can define:

* **Minimum price:** the lowest value a rule can apply.

* **Maximum price:** the highest value a rule can apply.

If a rule generates a value below the minimum or above the configured maximum, the system will apply the defined limit.

![1.00](https://storage.googleapis.com/knowledge-hub-8987c.firebasestorage.app/images/ab9190ae575799ae.webp)

### **Exclusions**

Exclusions allow you to protect specific dates from automatic price changes, such as holidays or special events.

To create an exclusion:

1. Access the **\[Exclusions]** section.
2. Click on **\[Create new exclusion]**.
3. Enter a name and select the desired date.
4. Click on **\[Save]**.

No dynamic pricing rule will be applied to the excluded dates.

![1.00](https://storage.googleapis.com/knowledge-hub-8987c.firebasestorage.app/images/479d9d1275d0c279.webp)

### **Occupancy calculation for groups**

Define how occupancy will be calculated for **clone groups** and **rate groups**:

* **Grouped:** considers the group occupancy.

* **Individual:** considers the occupancy of each listing.

This setting is used by dynamic pricing rules when evaluating occupancy to apply price adjustments.

![1.00](https://storage.googleapis.com/knowledge-hub-8987c.firebasestorage.app/images/bf11d73293c934ed.webp)

### **How to view the results**

#### **Pricing Screen**

This page **(yourwebsite.Stays/net/i/external\_prices)** displays the prices of your listings with the dynamic pricing identification\*\*: (Rule Name)\*\* on the dates a rule was applied.

If prices are not updated immediately, change a filter (for example, the displayed period) to refresh the view.

#### **Reservation History**

In the **Reservation History** section, you can view the list of reservations, the final price applied, and the rule used to define the price.

![1.00](https://storage.googleapis.com/knowledge-hub-8987c.firebasestorage.app/images/d3062c587b330020.webp)

#### **Listing Occupancy**

The occupancy rate of the listings is displayed as a percentage and calculated based on the number of days reserved in the next 365 days.

To view the details of a specific listing, click **\[View details]**.

[!WARNING] **Important:** Occupancy rates are automatically updated within **5 to 15 minutes** after a reservation is created or modified.

![1.00](https://storage.googleapis.com/knowledge-hub-8987c.firebasestorage.app/images/10beefefa4ba59cc.webp)

#### **Reservation page**

Reservations impacted by a dynamic pricing rule display an identifier with the name of the applied rule, making it easier to review the adjustment made.

\[!TIP]**Still have questions?** **[Click here](https://academy.stays.net/en/support/solutions/articles/stays_doc_1781526304508-faq-regras-de-precificacao-dinamica/)** to view the Dynamic Pricing Rules FAQ.
