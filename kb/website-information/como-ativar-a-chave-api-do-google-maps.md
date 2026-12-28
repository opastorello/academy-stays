---
title: "How to activate the Google Maps API key?"
document_id: "36000111197_en_us"
slug: "como-ativar-a-chave-api-do-google-maps"
lang: "en-US"
portal: "academy"
category: "website-information"
category_id: "36000006125"
category_name: "Informações Sobre Site"
subcategory: "Google Maps"
subcategory_id: "2923740fe800e250"
source: "https://academy.stays.net/pt-BR/support/solutions/articles/36000111197-como-ativar-a-chave-api-do-google-maps-"
updated: "2026-05-18"
created: "2026-01-15"
content_hash: "c5bf908c255fdc18"
---

# How to activate the Google Maps API key?

In order to have a website that presents visitors with listings distributed on the Google Maps platform, it is important that you have enabled a Google Maps project in your account and integrate it with Stays.

In addition to providing a good experience for your visitors, this generates some insights about the map views.

**To activate and configure the security of the APIs, follow the steps below:**

1. Visit the [Google Maps platform page](https://mapsplatform.google.com/intl/pt-BR_br/) and click on **\[Create an account]**;
2. Select the three options presented to get the required APIs;
3. Click on **\[Continue]**;
4. In the \[Selecione um projeto] step, create a project or select an existing one;
5. Agree to the terms of service and click on **\[Continue]**;
6. Create a new billing account with the Google Maps platform

   \[!WARNING]*This step is required to complete the process and you will need an international credit card to proceed as per Google guidelines. There is a free monthly Google credit in relation to the volume of use of the tool.*
7. **Configure security restrictions (Essential):** In the Google Cloud Console, access your key and, in "Application restrictions", select **HTTP referrers (websites)**. Enter your website domain to ensure that the key is only used by you.

   \[!INFO]***Why restrict?*** *Keys without domain restriction can be misused by third parties, which can generate unexpected financial costs and reach the limit of your billing.*
8. Activate your Google Maps platform and copy the generated API key to put on your Stays.

**Security best practices:**

* Never share your API key in public forums or open source code.

* Regularly monitor consumption in your Google Cloud dashboard to identify atypical uses.
