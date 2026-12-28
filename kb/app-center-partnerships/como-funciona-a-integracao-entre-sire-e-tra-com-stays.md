---
title: "How the SIRE and TRA integration with Stays works"
document_id: "stays_doc_1778777566760_en_us"
slug: "como-funciona-a-integracao-entre-sire-e-tra-com-stays"
lang: "en-US"
portal: "academy"
category: "app-center-partnerships"
category_id: "36000193061"
category_name: "App Center - Parcerias"
subcategory: ""
subcategory_id: ""
source: ""
updated: "2026-10-22"
created: "2026-05-14"
content_hash: "94410f7fbf4cd6ee436262a1cc8fd939bb2c6dc93975f2f7a8b6748e6f624f7b"
---

# How the SIRE and TRA integration with Stays works

\[!WARNING]**This feature is in beta** and may undergo adjustments during this period.

In Colombia, listings must meet different requirements related to guest registration and reporting. Among them, two of the main obligations are the **SIRE** and the **TRA**.

Although both are related to the guest stay, each serves a different purpose and is managed by a different authority. All guests included in the reservation must complete the form with the information required for SIRE and TRA submission.

> \[!TIP]In the case of minors traveling unaccompanied by their legal guardians, it will be necessary to upload a travel authorization document.

### **What is SIRE?**

The **SIRE (Sistema de Información para el Reporte de Extranjeros)** is a platform of Migración Colombia focused on the registration and migratory control of foreign guests staying in Colombia.

Through it, accommodations must report information such as:

* entry and exit of foreign guests

* identification data as per official document

* origin and destination of travel

### **What is the TRA?**

The **TRA (Tarjeta de Registro de Alojamiento)** is a mandatory record required by the Ministry of Commerce, Industry and Tourism to document the accommodation of all guests in Colombia, regardless of nationality.

The record includes information such as:

* guest's personal data

* reservation information

* length of stay

* prices and conditions of the stay

### **Before Activating SIRE and TRA**

Before configuring in Stays, verify that you have the data below. They are provided by the responsible agencies and are necessary to complete the integration:

* hotel code

* city code

* active registration in SIRE

- Active RNT (Registro Nacional de Turismo)

- RNT Token

[!TIP]With your active RNT, customers should access the MinCIT website and request the token from <u>**[this](https://pms.mincit.gov.co/token/)** </u><u>***[site](https://pms.mincit.gov.co/token/)***</u> dedicated to the service.

### **How to activate and configure SIRE and TRA in Stays**

* **Activate in the App Center:**

1. Access the **\[App Center > Automations > SIRE and TRA (beta)]** menu.
2. Click on **\[Active]** and save.

![1.00](https://storage.googleapis.com/knowledge-hub-8987c.firebasestorage.app/images/86369158f7a07261.webp)

* **Configure contract template via code**

1. In the menu, go to **\[Catalog > Print Templates > Master Templates > Rental Agreement]**
2. Select the language in Spanish **\[ES]**
3. Copy the code **[here](https://docs.google.com/document/d/1pJl6K5PMGp6Kal3SsbV6dQxjeNGSsIf4Clu69aOhRnI/edit?usp=sharing)** and paste it in **\</>** to generate the contract template
4. Save the changes and preview the contract in **\[Preview]** to see the PDF template

![1.00](https://storage.googleapis.com/knowledge-hub-8987c.firebasestorage.app/images/6162c2e35fcd9aea.webp)

\[!WARNING]After setting up via code, you can freely edit the contract content.

The sections highlighted in red can be changed, while those highlighted in blue correspond to system variables. The contract provided is just a standard template, created to avoid sending blank documents, as its completion is a requirement of the Colombian government.

![1.00](https://storage.googleapis.com/knowledge-hub-8987c.firebasestorage.app/images/6c29a554d324f36d.webp)

<br />

* **How to send the form and the automatic email to the guest**

The form can be submitted manually via the three dots (⋮) on the home page or through automatic submission by accessing the menu **\[Catalog > Email Templates > Master Templates > res. contract pdf]**. To copy the code and paste the email template, **[click here](https://docs.google.com/document/d/1v0SGAaShTteEKzJppfz7FT0Z6JhexGADNeZw09Et-uY/edit?usp=sharing)**.

The automatic email template can be accessed in the system via the menu **\[Catalog > Email Templates > Master Templates > res. automatic confirmation].** To copy the code and paste the form template, **[click here](https://docs.google.com/document/d/1uIbYVc0wCkLb0h1XABnGyjOKH6h6ogGsltbfM1TEcWM/edit?usp=sharing).**

<br />

* **Configure contract copy**

**⚠️ Attention!** Currently <u>we do not store a copy of the contract</u>. If you wish to keep this record with the complete reservation details, set up an email to receive copies of the generated contracts by following the step-by-step guide below.

1. Go to the **\[Settings > Emails > Language]** menu and make sure your system's default language is set to Spanish
2. To receive a copy of the contract, still in Settings, go to **\[Emails > General > Receive email copy]**
3. Then, still on the **\[Settings > Emails]** screen, click **\[Booking]**
4. In **\[Booking statuses]**, select **\[reservation]** and **\[contract]**
5. In **\[+ Recipients]**, enter your email to receive a copy
6. Save the changes on the green button in the upper right corner

\**\[To follow the step-by-step configuration, click here.]\(<https://app.getdemo.com.br/d/6dc8844b-3bc2-472b-b5a4-1b503d83c612>)\**

<br />

* **Add Terms and Conditions from the contract copy**

1. Go to the **\[Website & Template Manager > Website editor > Pages > Terms and Conditions]** menu and rename it to **Contract**

   * If you don't have this page created, click on **\[New Page]** in the upper right corner of the screen and configure it to add it
2. Copy the contract template **[here](https://docs.google.com/document/d/1J21XgMHiuVfBcHtHK9i0d2flKvZyCRXDtvax99vzWmA/edit?usp=sharing)**, select the Spanish language **\[ES]** and paste the content
3. Click the blue **\[Save]** button in the upper right corner of the screen

**\[To view the step-by-step guide, click here.]\(<https://app.getdemo.com.br/d/9c38cfd8-b531-4b2d-a2c2-c1e2c0854b24>)**

<br />

* **Instructions for using SIRE and TRA in the system**

1. Go to the side menu and click on **\[SIRE and TRA]**
2. The first tab is the **\[Módulo de gestión]**. There, you can filter the period, check-in, checkout, guests SIRE/TRA status, property, etc.
3. In the table, you can track guest information and monitor the documentation process. The statuses appear as: pending, approved, downloaded, ready to send, etc.
4. By clicking on the desired property in the table, you will see a new window with guest information and verification indicating the complete or incomplete fields.
5. The second tab **\[Historial]** refers to the history of SIRE files that can be downloaded.
6. The third tab is **\[Inmuebles]**. There you fill in the property data to configure it. For TRA activation: RNT and RNT Token and for SIRE: Hotel Code and City Code.

> \[!INFO]
> **Important:** in the **\[Inmuebles]** tab, the **\[Propagar RNT, Token y Ciudad a inmuebles de la misma propiedad]** option comes checked. While it is checked, the **RNT**, **RNT Token** and **Cód. Ciudad** you fill in for one listing are copied to all listings of the same property. To use different data for each listing, uncheck the option before filling in the fields.

![1.00](https://storage.googleapis.com/knowledge-hub-8987c.firebasestorage.app/images/e6d3042d30411ba0.webp)

7. Done! Your SIRE and TRA configuration is complete.

See below for an interactive step-by-step guide on how SIRE and TRA work in your system:

<iframe id="getdemo-player" width="100%" height="600" src="https://app.getdemo.com.br/d/227576ec-55aa-47b8-8bed-8d0da2d3450d" style="border: none;" allow="autoplay; fullscreen"></iframe>

<br />

[!INFO]After filling out the **RNT** and the **RNT Token**, the **TRA** records are automatically sent by Stays. For **SIRE**, Stays generates the necessary files for submission, but the upload must be done manually on the Migración Colombia portal.
