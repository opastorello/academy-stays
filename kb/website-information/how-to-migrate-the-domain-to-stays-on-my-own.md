---
title: "How to migrate the domain to Stays on my own"
document_id: "36000109507_en_us"
slug: "how-to-migrate-the-domain-to-stays-on-my-own"
lang: "en-US"
portal: "academy"
category: "website-information"
category_id: "36000006125"
category_name: "Informações Sobre Site"
subcategory: "Migração de Domínio"
subcategory_id: "eee7c0cdccaa0306"
source: "https://academy.stays.net/en/support/solutions/articles/36000109507-how-to-migrate-the-domain-to-stays-on-my-own"
updated: "2026-12-17"
created: "2026-01-15"
content_hash: "500c0bb287de495ed50f79fcad2d01809e17b4430823bf26c4b494667820280e"
---

# How to migrate the domain to Stays on my own

Before proceeding with the reading of this article, it is important that you have already completed the steps below:

-   Purchased and registered a domain (e.g. **mystaysdomain.com**).

> [!INFO]
> It is not necessary to hire a SSL certificate with external tools, as it will be added automatically during the domain migration.

  

To migrate the registered content on Stays to your domain with no help from our team, you must access the provider and open the DNS editor of the desired domain. When you get there, do the following actions:

| Step |     | **Summary** | Details |
| --- | --- | --- | --- |
| **1** | **Set the A registration for the IP of Stays** | Replace the value by our IP: **52.71.72.242**. | **GoDaddy example**  <br><br>![](https://storage.googleapis.com/knowledge-hub-8987c.firebasestorage.app/images/136b20c82263d7de.png) |
| **2** | **Set the CNAME registration** | On the **CNAME** registration, you should replace the current value with **cn01.stays.net**. |     |
| **3** | **Let us know through sac@stays.net that you have already done these actions. Our team will validate the action the domain will have your Stays content.** |     |     |

> [!NOTE]
> If you want to use Stays as a subdomain for your website, **[the process for CNAME and A has slight variations](/en/support/solutions/articles/36000310687-how-to-configure-a-and-cname-registrations-in-subdomains-)**.
