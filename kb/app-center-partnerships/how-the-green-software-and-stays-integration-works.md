---
title: "How the Green Software and Stays integration works"
document_id: "stays_doc_1791634596006"
slug: "how-the-green-software-and-stays-integration-works"
lang: "en-US"
portal: "academy"
category: "app-center-partnerships"
category_id: "36000193061"
category_name: ""
subcategory: "Green Software"
subcategory_id: "stays_cat_1796247788387"
source: ""
updated: "2026-12-03"
created: "2026-10-10"
content_hash: "beb548460a160ef5cccb13ab97767a7aa1d08c7fd45c5e5429cc91a07708aab3"
---

# How the Green Software and Stays integration works

Green Software is a custom software development company. It doesn't offer a ready-made tool to turn on: you hire the development of your own system, built for your operation, which connects to your Stays account through the Open API.

> \[!INFO]
> **Important:** you hire Green Software directly. Stays doesn't take part in the negotiation and doesn't add any charge to your invoice for this connection.

### **What does Green Software do?**

It develops custom systems that read and update information in your Stays account. For example, a dashboard that brings together reservation and guest data the way your team works.

Since each project is built for one client, what the system does changes from case to case. There is no standard feature.

Besides integrations with Stays, Green Software also develops:

* condominium management software (Green Condomínio);

* access control automation (Sistema de automação Green);

* employee attendance management with biometric records;

* clinic management software.

To get to know the company and its clients, visit the Green Software website. **[Learn more.](https://www.greensoftware.com.br/)**

### **When should you hire Green Software?**

* when your operation needs a specific solution that no App Center partner offers;

* when you're looking for a technology solutions provider or, in more specific cases, you have a developer on your team (such as a systems analyst) who needs a support tool for development.

If you're looking for a ready-made tool, first check the partners available in the **\[App Center]**.

> \[!INFO]
> **Important:** Green Software is available on all Stays plans and, for now, serves only the Brazilian market.

### **How does the integration work?**

The Green Software system accesses your account through the Stays Open API, using the credentials you release in the App Center. You choose whether it accesses all active listings or only the listings you select.

If the project uses real-time notifications (webhooks), Green Software provides the link that will receive these notifications.

### **Step 1. Agree on the project with Green Software**

Contact Green Software to explain what you need, get a quote and align the project. After that, turn on the integration in Stays.

### **Step 2. Turn on the app in Stays**

1. Go to **\[App Center > Others > Green Software]**.
2. Under **App info**, click **\[Active]**.
3. Under **App Settings**, in the **Is this connection managed by listing?** field, choose an option:

   * **\[Yes]:** you choose which listings Green Software accesses;

   * **\[No]:** Green Software accesses all active listings.
4. Under **Search for cloned groups as individual listings?** and **Search for price groups as individual items?**, click **\[Yes]**. This way, each listing is treated as its own unit in the Green Software system.
5. Under **API Keys**, copy the **Login** and **Password** from the **Authorization** field and send them to Green Software. These details give their system access.
6. Under **Notifications link**, paste the link sent by Green Software.
7. Click the green button with the floppy disk icon to save.

### **Step 3. Choose the listings**

Do this step if you selected **\[Yes]** in **Is this connection managed by listing?**.

1. Go to **\[Channel Managers Dashboard > Green Software]**.
2. Select the listings Green Software will access.

Done! Green Software can now access your account information.

> \[!INFO]
> **Important:** in some integrations, the partner can only read the information if the listing is active on the website sales channel. If the connection returns an error, check this point.
