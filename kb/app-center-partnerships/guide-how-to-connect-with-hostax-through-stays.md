---
title: "Guide: How to connect with Hostax through Stays"
document_id: "stays_doc_1790024582341"
slug: "guide-how-to-connect-with-hostax-through-stays"
lang: "en-US"
portal: "academy"
category: "app-center-partnerships"
category_id: "36000193061"
category_name: ""
subcategory: ""
subcategory_id: ""
source: ""
updated: "2026-09-25"
created: "2026-09-21"
content_hash: "54cb2ffca703d0886fcfbaeb8ccdd9c002250632cb75be23d6129eba0142f04a"
---

# Guide: How to connect with Hostax through Stays

\[!WARNING]**Attention:** Hostax is a Brazilian company and its service is available in Brazil only.

Hostax is a tax management platform for short-term rentals. Through the integration, it reads your properties, listings and reservations on Stays and uses that data to issue invoices, generate DARF tax forms and handle your operation's tax obligations.

> \[!INFO]
> **Important:** Hostax issues invoices in Brazilian reais. Activating the app in the App Center already grants access to the required data - you do not need to purchase the Stays API separately, on any plan.

### **Discount for Stays customers**

Stays customers get a 50% discount on the Hostax Partner plan membership fee.

### **Before you start**

To connect, you need:

* A Hostax account with the tax registration completed - CNPJ or CPF, an address with the municipality's IBGE code, and an A1 digital certificate when the municipality requires one. This registration belongs to Hostax and is what enables invoice issuing;

* Listings with the address filled in on Stays, because the municipality is what defines the NFS-e rule.

### **Step 1. Activate Hostax in the App Center**

1. Access **\[App Center > Administration and Finance]** and find **Hostax**;
2. Click on **\[Active]**.

### **Step 2. Copy your API credentials**

On **\[API Keys > Authorization]**, copy the **\[Login]** and the **\[Password]**.

\[!WARNING]**Attention:** the API keys login and password give access to your account's data. Share this pair with Hostax only, once, and with no one else.

### **Step 3. Connect your account in the Hostax dashboard**

1. Access your Hostax dashboard;
2. Open the Stays connection screen;
3. Enter the login and password you copied in step 2;
4. Confirm the connection.

If the credentials are refused, Hostax shows the error on the connection screen itself, with guidance on where to find the login and password.

### **Step 4. Import your properties and listings**

The import runs on demand: you click to import, see a preview and confirm. Nothing changes in your tax registration on its own.

When you change a listing's address on Stays, the change appears in the next import, for you to approve.

### **How the synchronization works**

* **Reservations:** Hostax queries Stays every 15 minutes and brings in new, changed and cancelled reservations.

* **Daily sweep:** every day at 5 AM, Hostax reviews reservations whose checkout has already passed, to make sure no completed stay is left without an invoice.

### **What the integration does not cover**

* **Reservations in foreign currency:** the invoice is issued in Brazilian reais, so the conversion rule must be defined with your accountant.

* **Reservations whose listing was deleted on Stays:** without the listing, the reservation is not linked to any unit and stays out of the automatic issuing.

### **Where to get help**

Questions about invoice issuing, DARF, taxation and tax setup are answered by **Hostax support**, which serves all customers, including those who arrive through Stays. If a case needs Stays, Hostax forwards it.
