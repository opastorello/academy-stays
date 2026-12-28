---
title: "Guide: how the integration between Xenios Host and Stays works"
document_id: "stays_doc_1794937810866"
slug: "guide-how-the-integration-between-xenios-host-and-stays-works"
lang: "en-US"
portal: "academy"
category: "app-center-partnerships"
category_id: "36000193061"
category_name: ""
subcategory: "Xênios Host"
subcategory_id: "stays_cat_1795009177770"
source: ""
updated: "2026-12-21"
created: "2026-11-17"
content_hash: "dcf6dcaa0b820b76f914fa78827647cc4968866715851d03bdb668bb2acf0866"
---

# Guide: how the integration between Xenios Host and Stays works

**Xenios Host** is a Colombian platform that automates the stay operation after the reservation reaches Stays: document registration, government reports, electronic invoices, access codes and extra charges to the guest.

Stays keeps distributing your listings and receiving reservations from the channels. Xenios uses that data to handle what happens next. That's why Xenios isn't a channel manager and doesn't replace Stays.

> \[!NOTE]
> **Xenios Host is only available for operations in Colombia**, on the Stays Super Host, Professional, Administrator and Agency plans.

### **What Xenios Host does**

**Digital registration and contract**

The guest receives a link with the host's branding, takes a photo of the front and back of their ID, and the Xenios AI fills in the details. After registering, the main guest signs the contract and gets access to the portal with the arrival instructions. The guest screens are in Spanish and English.

**SIRE and TRA reporting**

With the registration data, Xenios sends the mandatory TRA (MinCIT) and SIRE (Migración Colombia) reports.

The SIRE report is sent automatically, directly to the Migración Colombia portal, at check-in and checkout. For this to happen, you need:

* your SIRE business credentials registered in Xenios;

* the digital registration completed;

* at least one foreign guest in the reservation.

The report is sent from 11:30 PM on the day of the check-in or checkout. If the registration is completed later, Xenios catches up on up to two days back. If something fails, you get an alert. A report with an uncertain result isn't resent automatically, to avoid duplicate records.

> \[!WARNING]
> **Attention:** Stays also has its own SIRE and TRA feature. If it's active and the RNT Token is registered in Stays, both Stays and Xenios send the TRA automatically, and it may be reported twice. To avoid this, keep TRA reporting active in only one of the two. The SIRE doesn't have this risk, because Stays doesn't send it automatically. Want to know how the Stays feature works? **[Learn more.](/en-US/support/solutions/articles/stays_doc_1778777566760_en_us-como-funciona-a-integracao-entre-sire-e-tra-com-stays)**

**Electronic invoicing**

On the Xenios Max plan, the platform integrates with Siigo and creates an invoice for each reservation. The lodging invoice stays as a draft in Siigo, so you can review it and send it to the DIAN. Invoices for additional services are sent automatically.

**Smart locks**

With TTLock smart locks, Xenios creates the access code when the guest completes the registration. The code is valid for the reservation dates and is updated if the reservation changes.

**Payments and additional services**

With Wompi, Xenios creates payment links per reservation and lets you sell additional services to the guest, such as early check-in, late checkout, transfers and tours. When the guest buys an early check-in or a late checkout, Xenios blocks the adjacent night in the Stays calendar to prevent overbooking.

**AI messaging**

Xenios reads and replies to the Airbnb and Booking.com conversations that reach Stays, as well as WhatsApp. On the Xenios Max plan, there are three assistants:

* a **copilot**, which suggests replies for you to review;

* a **pilot**, which replies on its own outside business hours, if you turn it on;

* a **WhatsApp booking agent**, which checks availability and price in Stays, creates the pre-reservation, sends the payment link and confirms the reservation when the guest pays. If the guest doesn't pay, the pre-reservation is canceled. If the conversation gets complicated, it hands it over to a person.

### **What the integration does in Stays**

Xenios connects to Stays through the API, using the app's own credentials. The integration can:

* view listings, reservations, clients, the calendar (prices and availability), house rules and conversations;

* register guests as clients and create pre-reservations (the ones from the WhatsApp agent);

* record the payment platform and the reservation payments;

* block dates in the calendar (the adjacent night of an early check-in or late checkout);

* send messages in conversations;

* mark the TRA and SIRE status in the reservation.

On the current plans, Xenios only views prices. Availability changes in two cases: when the guest buys an early check-in or a late checkout, and when the booking agent creates a pre-reservation.

Sync happens in real time: Xenios receives Stays notifications about new, changed or canceled reservations and new messages. It also runs a check about every hour to catch any missed notification. Listing content (photos, amenities, rules, times and address) is updated when you click **\[Sincronizar con Stays]** in Xenios.

### **How to activate Xenios Host**

**In Stays**

> \[!INFO]
> **Important:** to see the app credentials, you need to have two-factor authentication (2FA) active on your profile. Haven't turned it on yet? **[Learn more.](/en-US/support/solutions/articles/stays_doc_1783536968749_en_us-como-configurar-o-google-authenticator)**

1. Go to **\[App Center]** and open **\[Listings Management]**.
2. Click **\[Xenios Host]** and, under **\[App info]**, click **\[Active]**.
3. Under **\[App Settings]**, select **\[Yes]** for both questions: **\[Search for cloned groups as individual listings?]** and **\[Search for price groups as individual items?]**.
4. In the **\[API Keys]** section, click **\[Add Account]** to generate the login and password. You don't need your own Stays API subscription. If there's a notification link field, leave it empty: Xenios already receives the updates through the app.
5. Copy the address shown in **\[System URL]**. You'll use it in Xenios.

**In Xenios**

The host interface is only available in Spanish. That's why the button and field names below are in Spanish.

1. Create your account on the **[Xenios sign-up page](https://app.xenios.host/registro)**. The Free plan doesn't require a card.
2. Click **\[Conectar mi PMS]** and choose **\[Stays.net]**.
3. Fill out the fields with the details you generated in Stays:

   * **\[URL de tu cuenta Stays]**: the address shown in **\[System URL]**;

   * **\[Client ID]**: the app login;

   * **\[Client Secret]**: the app password.
4. Click **\[Guardar credenciales]**. When the connection is validated, you'll see **\[Configurado]**.
5. Click **\[Reimportar desde cero]** to import your listings and your reservation history.
6. Go to **\[Admin > Propiedades]** and turn on sync for each listing you want to connect. The switch changes from **SYNC OFF** to **SYNC ON**.
7. Connect the optional modules according to your plan: TRA token and RNT for each listing, SIRE user, Siigo, TTLock, Wompi and Meta (WhatsApp, Instagram and Facebook).

> \[!WARNING]
> **Attention:** listings arrive in Xenios with sync turned off on purpose, because Xenios charges per synced listing. This way, you choose which ones to connect. You make this choice in Xenios, not in Stays.

Done! Reservations for your synced listings appear in the Xenios **\[Dashboard]** menu. On the first import, older reservations may take a little longer to arrive.

> \[!NOTE]
> **The Xenios charge doesn't appear on your Stays invoice.** You sign up for and pay Xenios directly with the partner. Want to see the plans and pricing? **[Learn more.](/en-US/support/solutions/articles/stays_doc_1794940249127-faq-xenios-host-frequently-asked-questions-about-plans-pricing-and-use)**

### **What Xenios doesn't do**

* **It doesn't work outside Colombia.**

* **It doesn't file or pay the FONTUR contribution.** It prepares the quarterly settlement draft; filing and paying it is your responsibility.

* **It doesn't send the lodging invoice to the DIAN on its own.** It leaves the invoice as a draft for you to send.

* **The pilot doesn't reply without setup.** You need to set it up and turn it on.

Have other questions about Xenios, such as credentials that don't work or listings that don't sync? **[Learn more.](/en-US/support/solutions/articles/stays_doc_1794940249127-faq-xenios-host-frequently-asked-questions-about-plans-pricing-and-use)**
