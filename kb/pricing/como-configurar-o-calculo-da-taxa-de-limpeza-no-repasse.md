---
title: "How to configure the cleaning fee calculation for payouts"
document_id: "stays_doc_1786647051412_en_us"
slug: "como-configurar-o-calculo-da-taxa-de-limpeza-no-repasse"
lang: "en-US"
portal: "academy"
category: "pricing"
category_id: "36000006127"
category_name: "Precificação"
subcategory: "Configuração de Taxas Adicionais"
subcategory_id: "36000214279"
source: ""
updated: "2026-09-14"
created: "2026-08-13"
content_hash: "bd4be44fe44f0285"
---

# How to configure the cleaning fee calculation for payouts

The cleaning fee setting defines how this amount is included in the forwarding calculation between the company and the owner.

\[!WARNING]**Attention:** depending on the commission calculation configuration, the cleaning fee may not be considered in the forwarding. In these cases, it is not necessary to configure it to be deducted from the owner. First, check the commission calculation configuration before making this adjustment.

There are three possible scenarios for the distribution of the cleaning fee:

1. The cleaning fee is included in the forwarding calculation and is divided between the company and the owner according to the configured percentages.

2. The cleaning fee is deducted from the owner, and the entire amount remains with the company.

3. The cleaning fee belongs entirely to the owner. In this case, the forwarding is made through accounting transactions, as explained in **\[Case 3]**.

<br />

### **How to set up**

1. Access the **\[Catalog > Auxiliaries]** menu.

2. Select **\[Fee management]**.

3. Under **\[Should the fee be deducted from the owner during the reservation forwarding?]**, choose:

   * **\[No]** so that the cleaning fee is considered in the payout calculation, following **Case 1**.

   * **\[Yes]** to deduct the cleaning fee from the owner.

4. If you selected **\[Yes]**, define under **\[Should the fee be deducted before or after the commission is calculated?]** whether the deduction occurs **\[Before]** or **\[After]**.

5. Save the changes.

\[!INFO]***Important:*** *When selecting* **\[Before]**, the fee is deducted before the percentage calculation. *When selecting* ***\[After]**, the commission is calculated first and the fee is deducted afterwards, changing the final payout amount.*

![1.00](https://storage.googleapis.com/knowledge-hub-8987c.firebasestorage.app/images/0849a696136c5551.webp)

<br />

### **Case 1 — Fee divided between company and owner**

The cleaning fee is included in the amount used to calculate the forwarding.

**Example:** if the property has nightly rates + R\$ 150 cleaning fee, the percentages of 20% for the company and 80% for the owner will be applied to the total amount.

### **Case 2 — Fee deducted from the owner**

The cleaning fee is deducted before the forwarding calculation.

**Example:** if the fee is R\$ 150, this amount is subtracted from the total accommodation cost before the percentages are applied. Thus, the company keeps the entire fee, and the 20% and 80% percentages are applied only to the remaining amount.

### **Case 3 — Owner-exclusive Fee**

In this scenario, the cleaning fee belongs entirely to the owner and is not shared with the company.

There is no automatic configuration for this scenario. To assign the value to the owner, record two transactions:

* A transaction of **\[Accounts Payable]**, as a debit in the company's accounting.

* A transaction of **\[Accounts Receivable]**, as a credit in the owner's accounting.

With these records, the cleaning fee amount is correctly attributed to the owner's accounting.
