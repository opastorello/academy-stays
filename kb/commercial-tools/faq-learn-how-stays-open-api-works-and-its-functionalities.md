---
title: "FAQ | Learn how Stays open API works and its functionalities"
document_id: "36000531215_en_us"
slug: "faq-learn-how-stays-open-api-works-and-its-functionalities"
lang: "en-US"
portal: "academy"
category: "commercial-tools"
category_id: "36000006130"
category_name: "Ferramentas Comerciais"
subcategory: "API Aberto Stays (Open API)"
subcategory_id: "f7e5cabaf618c4c4"
source: "https://academy.stays.net/en/support/solutions/articles/36000531215-faq-learn-how-stays-open-api-works-and-its-functionalities"
updated: "2026-02-23"
created: "2026-01-15"
content_hash: "f30a2c9653f3b02a"
---

# FAQ | Learn how Stays open API works and its functionalities

### **What is the open API?**

The Stays Open API is an interface that allows the integration of functionalities with other platforms. By that, developers can create customized solutions for their own system.

### **How to activate Stays API?**

Access **[App Center > Stays API > External API]**, select **[Active]** and click the save button. You will see your access credentials after activation.

### **How does the API billing work?**

The charge is $19 per month. This amount will be automatically included in your invoice and charged monthly while the API is activated on your system. It can be deactivated at any time.

### **Does Stays have a partnership with any developer for the API?**

We don't have any partnerships. You can hire a developer on your own and send our **[complete documentation](https://stays.net/external-api/#introduction)** to check all the information.

**What can I do with the API?**

Check out some examples of using the endpoints available in our API.

**[Reservations via partners](https://stays.net/external-api/#booking-checkout-api)**

It checks the possibility of reservation and returns the link for the guest to complete the reservation. The guest will be created within the Stays system if they don't exist.

-   It is usually used for external apps to create reservations through the website. In this case, the reservation data gets at Stays with the name of the partner (external app) that generated the reservation.

**[Promo codes (coupons)](https://stays.net/external-api/#promo-code-api)**

It allows creating, managing, and reading promo codes from the system.

-   Often used for marketing campaigns. As an example, if you integrate it with guest endpoints, you can automate coupon creation processes for birthdays.

**[Reservations](https://stays.net/external-api/#booking-api)**

It allows searching for available listings, calculating the price of a specific listing, managing reservations and clients.

-   It is often used to manage reservations externally, such as in apps or external web pages. With the API, it's possible to create an app that allows third parties (guests or collaborators) to manage reservations, whether they are existing or new reservations (reservation creation endpoint).

**[Finance](https://stays.net/external-api/?_gl=1*aj9ymq*_gcl_aw*R0NMLjE3MzA5MTI5MjkuQ2p3S0NBaUF1T2llQmhBSUVpd0FnakN2Y2liNW9xaUZ1TnJrc0o0azNkVW96SEw2LTQ4eE9WeUY3N1JCOTY0d0Z3QUx1a1dRMzg0OFFSb0N4NWdRQXZEX0J3RQ..*_gcl_au*NTg0MDk5NDAyLjE3MzA4MjM3NTQ.*_ga*OTYyMDU5OTUuMTcxNTE3NTQyNQ..*_ga_N387VNC565*MTczMTkzOTYxMi4xNzcuMS4xNzMxOTQwMjI2LjU4LjAuMA..*_fplc*Q1d1SlFqNlRLOEluUlJrJTJGJTJGRGRnR21VSE9MUVhCazdqMU5hb3pNb04wNGVkVWE0czBkU2tUQlM0bmN0JTJGdFZ5MzhreXdkVFFMU0pWa2FBQnhoSjkySHNuZ09EQVZNTGFYck1NZDM3R3Q5SEJMZjV5RWV4NE1oSlRUMjJDd293JTNEJTNE#finance-api)**

It allows managing bank accounts for payments on the website and reading records present in the owners' statement.

-   Often used to integrate reservation information into external apps. **Important:** there's no interbank link, that means that bank transactions don't happen through Stays. The integration works the same way as our system, only for recording and validating payments.
-   It's also possible to use it to integrate the balance data of each owner and, with that, create customized solutions.

**[Listing calendar](https://stays.net/external-api/#listing-calendar-api)**

Get information about availability, prices, and restrictions for a specific period. Allows updating prices and restrictions.

-   It can be used to mirror the general calendar screen in an external management system, such as PriceLabs.

**[Prices](https://stays.net/external-api/#prices-api)**

It allows managing pricing rules by season.

-   It works similarly to the listing calendar module. The calendar is used for the night pricing model, while the pricing is for the period pricing model.
-   Often used for external management of seasons and events.

**[Content](https://stays.net/external-api/#content-api)**

It returns, manages, and creates information related to the content of properties and listings created on the system. It can be used to manage descriptive content, rooms, and groups.

-   It's often used to manage content externally and also to create pages or external apps that need to be filled out with the system's content, such as a guest app.

**[Custom fields](https://stays.net/external-api/#global-settings-api)**

It only includes the functionality of custom fields in the system. There are four endpoints to read, create, edit, and delete the system's custom fields.

-   It can be used for various operations. The most common is to use the custom field to communicate information about the listing to the guest, such as the Wi-Fi password or socket voltage, for example.

**[External custom fields](https://stays.net/external-api/#app-settings-api)**

Used to customize the system experience. By that, you can manage custom fields that will be included externally on websites and apps, for example.

-   If you need a custom field not included on the system, you can use this endpoint to include fields in a registration form for an external application or website, for example.

**[Listing settings](https://stays.net/external-api/#listing-settings-api)**

Used for reading price, availability, and house rules settings. It's also possible to use it to change the parameters of house rules.

-   Generally used to generate external search filters and also to generate information about listings on an external page.

**[Webhook notifications](https://stays.net/external-api/#retrieve-extra-services-items)**

Used for the system to trigger notifications when something is changed.

-   Clients often use it for reservation creation logic. When a reservation is created on the system, we can send a webhook so that this reservation is also created on an external calendar.
-   It's possible to create various change automations with the webhooks we have in the documentation.
