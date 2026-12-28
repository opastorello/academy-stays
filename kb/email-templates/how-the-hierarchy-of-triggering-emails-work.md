---
title: "How the hierarchy of triggering emails work"
document_id: "36000211866_en_us"
slug: "how-the-hierarchy-of-triggering-emails-work"
lang: "en-US"
portal: "academy"
category: "email-templates"
category_id: "36000121181"
category_name: "Modelos de E-mail"
subcategory: "Edição de Modelos de E-mail"
subcategory_id: "514cebec8165d05d"
source: "https://academy.stays.net/en/support/solutions/articles/36000211866-how-the-hierarchy-of-triggering-emails-work"
updated: "2026-02-23"
created: "2026-01-15"
content_hash: "15723106ac997326"
---

# How the hierarchy of triggering emails work

It is necessary to pay attention to the hierarchy when setting up different email templates, as in relation to the triggering, the system sends only one of them. Check below how it works:

![](https://storage.googleapis.com/knowledge-hub-8987c.firebasestorage.app/images/ade6d857cbc7e001.webp)

| Template | Description |
| --- | --- |
| [**Templates for business partners (PARTNER TEMPLATES)**](/en/support/solutions/articles/36000000623-how-to-register-business-partners-) | It is the highest level of the triggering hierarchy. If the reservation is linked to a business partner that has personalized email communication, the content of these emails will prevail over the other levels. To have personalized email templates per partner, select **[Yes]** on the **[Email template]** field of the partner settings.  <br>**Note:** It is important to **[disable the automatic triggering emails of pre-reservations](/en/support/solutions/articles/36000191632-como-enviar-e-mails-de-pr%C3%A9-reserva-para-h%C3%B3spedes-de-otas-)**. However, if the template is disabled for other types of email on **[PARTNER TEMPLATE]**, the system sends one of the templates below. |
| **[Communication templates per section (GROUP TEMPLATES)](/en/support/solutions/articles/36000046750-faq-what-are-listing-groups-)** | In the absence of partner templates, the system looks for the content in this list. The template allows a different communication with listings' groups. To enable communication groups, click on the **[Communication with Guest]** role. |
| **MASTER TEMPLATES** | It is the most basic level of the triggering hierarchy. It is the last source of content triggering a specific email. The system has some preset templates to help you in the initial phase of using the system, but it is highly recommended that you check and make the necessary adjustments. |
