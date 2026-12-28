---
title: "How to set up my Stays.net email sender"
document_id: "36000080446_en_us"
slug: "how-to-set-up-my-stays-net-email-sender"
lang: "en-US"
portal: "academy"
category: "website-information"
category_id: "36000006125"
category_name: "Informações Sobre Site"
subcategory: "Migração de Domínio"
subcategory_id: "eee7c0cdccaa0306"
source: "https://academy.stays.net/en/support/solutions/articles/36000080446-how-to-set-up-my-stays-net-email-sender"
updated: "2026-09-14"
created: "2026-01-15"
content_hash: "2deab43ab9dfe6f7"
---

# How to set up my Stays.net email sender

Before you migrate to your own domain, the system sends your emails from the sender **<noreply@stays.net>**. For your messages to be sent from your customized sender, you need to set up the **[business email](/en/support/solutions/articles/36000272005-what-is-a-business-email-in-the-domain-migration-process-)** during the **[domain migration](/en/support/solutions/articles/36000047956-faq-what-is-domain-migration-)**. **Follow the steps below in the DNS editing panel of the domain on your provider.**

### **Step 1. Create a TXT record for the SPF** 

On the **\[Name]** field, enter your domain. On the **\[Value]** field, enter the following text:

v=spf1 include:spf.mandrillapp.com ?all

Each provider has a shortcut for domain - at GoDaddy, just put "@" and in other providers ".". If you already have an SPF, add our SPF to the code, like the example below:

v=spf1 include:**yourcurrentspf** include\*\*:spf.mandrillapp.com ?all\*\*

### **Step 2. Create 2 CNAME records for the DKIM**

On the **\[Name]** field, enter "mte1.\_domainkey.yourdomain.com". On **\[Value]**, enter “dkim1.mandrillapp.com“.

On the new **\[Name]** field, enter "mte2.\_domainkey.yourdomain.com". On **\[Value]**, enter “dkim2.mandrillapp.com“.

### **Step 3. Notify the Stays team your email address**

Enter via chat or **<sac@stays.net>** the sender email address of the automatic messages triggered by the system. Remember that the email must have the same domain as your website.

### **Step 4. Check your sender email inbox**

We will email you with the subject "Verify your domain for Mandrill". Forward this email to us so that the team can complete the process. **You do not need to click on the link in the email.**

Done! After that, your new email will be set up and will be the sender of the **[messages automatically triggered by the system.](/en/support/solutions/folders/36000009195)**
