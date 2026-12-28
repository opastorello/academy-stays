---
title: "How to set up A and CNAME records in subdomains"
document_id: "36000310687_en_us"
slug: "como-configurar-os-registros-a-e-cname-em-subdominios"
lang: "en-US"
portal: "academy"
category: "website-information"
category_id: "36000006125"
category_name: "Informações Sobre Site"
subcategory: "Migração de Domínio"
subcategory_id: "eee7c0cdccaa0306"
source: "https://academy.stays.net/pt-BR/support/solutions/articles/36000310687-como-configurar-os-registros-a-e-cname-em-subdom%C3%ADnios"
updated: "2026-08-20"
created: "2026-01-15"
content_hash: "73b93a97e1f792ac"
---

# How to set up A and CNAME records in subdomains

Follow the steps below:

1. **Access your domain provider's DNS panel**\
   Go to the provider where your domain is registered and access the DNS editing panel.

2. **Configure the A record**\
   Create or edit a record with the following information:

   * Type: A

   * Entry: blank, @, or .

   * Destination: **52.71.72.242**

   > \[!INFO]
   > **Note:** Some providers use the entry field as @, others leave it blank, or require a period. Check which option is accepted by your DNS provider.

   ![1.00](https://storage.googleapis.com/knowledge-hub-8987c.firebasestorage.app/images/0c0d16f0a1efe5be.png)

3. **Configure the CNAME record**\
   Create a record with the following information:

   * Type: CNAME

   * Entry: subdomain name

   * Destination: **cn01.Stays.net**

   ⚠️ I**mportant:** replace the entry value with the desired subdomain.\
   Example: to configure **reservas.seudominio.com**, use "reservas" as the CNAME entry.

4. **Migration to subdomains**\
   When migrating Stays content to subdomains, **do not edit existing A or CNAME records in the main domain**.\
   In this case, only **add new A and CNAME records** in the provider, informing the desired subdomain.

5. **Save the changes and wait for propagation**\
   After creating or updating the records, save the settings.\
   DNS propagation can take from a few minutes to 24 hours, depending on the provider.

6. **Finalize the migration with Stays**\
   Once the records are configured, contact Stays via chat or email at **[sac@stays.net](mailto:sac@Stays.net)** so that the subdomain migration can be completed.
