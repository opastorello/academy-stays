---
title: "How to activate PagBank (PagSeguro) on Stays"
document_id: "36000029974_en_us"
slug: "how-to-activate-pagbank-pagseguro-on-stays"
lang: "en-US"
portal: "academy"
category: "payment-channels"
category_id: "36000006123"
category_name: "Canais de Pagamento"
subcategory: "PagBank (PagSeguro)"
subcategory_id: "b358f4670fb9eb29"
source: "https://academy.stays.net/en/support/solutions/articles/36000029974-how-to-activate-pagbank-pagseguro-on-stays"
updated: "2026-02-23"
created: "2026-01-15"
content_hash: "7ef9dd265880be9e"
---

# How to activate PagBank (PagSeguro) on Stays

To activate the PagBank (PagSeguro) channel on Stays, follow the steps below:

### **Step 1. Register PagBank (PagSeguro) Channel**

1.  Access the **[Finance > Auxiliaries > Payment channels]** menu;
2.  Click on the **[+New Account or payment channel]** button and choose **[PagBank (PagSeguro)]**;
3.  Fill out the field **[API Settings]** with the PagBank (PagSeguro) credentials;
    -   You can ask for these credentials to PagBank (PagSeguro) team or **[click here](https://developer.pagbank.com.br/docs/token-de-autenticacao)** to check the full process.
4.  Activate the option Sandbox;
5.  In the field Currencies mark the option **BLR** and save the information.

> [!NOTE]
> **Important:** register a diferent channel for every payment method you want to use such as credit card, bank transfer, bank slip, etc

  

### **Step 2. Make tests with the new channel**

1.  Create a **test reservation** for every payment method registered (it can be R$1,00);
2.  Complete the payment with Sandbox option enabled;
3.  Go to **[Finance > Others > Payment logs]**;
4.  In the column **[Extra transaction details]**, copy the information from every payment;
5.  Send an email to PagBank (PagSeguro) with the copied data.

  

### **Step 3. Complete the PagBank (PagSeguro) activation**

1.  Go to **[Finance > Auxiliaries > Payment channels]** again;
2.  For each PagBank (PagSeguro) channel:
    -   Disable the Sandbox option;
    -   Update the credentials (the new data that PagBank \[PagSeguro\] sent);
3.  Make new tests:
    -   Create and pay test reservations again, but with the Sandbox option disabled
4.  Go to **[Payment logs]** and send this new information to PagBank (PagSeguro) as done in previous steps;
5.  All done! After PagBank (PagSeguro) confirms the tests, your payment channel will be active and ready to use on Stays.
