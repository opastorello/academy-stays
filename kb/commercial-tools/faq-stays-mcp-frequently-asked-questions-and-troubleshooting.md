---
title: "FAQ | Stays MCP: frequently asked questions and troubleshooting"
document_id: "stays_doc_1793219091242"
slug: "faq-stays-mcp-frequently-asked-questions-and-troubleshooting"
lang: "en-US"
portal: "academy"
category: "commercial-tools"
category_id: "36000006130"
category_name: "Ferramentas Comerciais"
subcategory: "API + MCP Stays"
subcategory_id: "36000225772"
source: ""
updated: "2026-12-23"
created: "2026-10-28"
content_hash: "9a620dc19ec0b1c0c0b85c259a3587ead182a36767997acb36ac18055f495104"
---

# FAQ | Stays MCP: frequently asked questions and troubleshooting

Quick answers to the most common questions about the Stays MCP. Want the complete step-by-step guide to connect your account? **[Learn more.](/en-US/support/solutions/articles/stays_doc_1793219025281-how-to-connect-your-stays-account-to-claude-and-chatgpt-with-mcp)**

## About the MCP

### **Is it the Stays AI?**

No. The MCP is the bridge between your Stays account data and the AI you already use, such as Claude or ChatGPT. You ask in everyday language, and your AI looks up the Stays data on the spot to answer.

### **Do I need to know how to code?**

Not to use the MCP in Claude or ChatGPT. You write the way you would speak. The **API**, which integrates Stays with a website, BI, ERP or automations, requires a technical team or a development partner.

### **Which AIs does it work with?**

With **Claude** and **ChatGPT**, and also with tools like **Claude Code**, **Cursor** and **VS Code**. It also works with automated agents, such as a check-in assistant. Your AI account must allow custom connectors, which depends on your plan. Check the help center for [Claude](https://support.claude.com/en/articles/11175166-get-started-with-custom-connectors-using-remote-mcp) and [ChatGPT](https://help.openai.com/en/articles/12584461-connecting-custom-mcp-servers-in-chatgpt).

### **What's the difference between the MCP and the API? Which plan should I choose?**

* **MCP** (R\$ 57/month): connects your AI to Stays. It's for those who want to ask questions and make requests in everyday language.

* **API + MCP** (R\$ 95/month): everything in the MCP plus direct access to the API, to integrate other company systems.

These are promotional launch prices and may change. The price for your account is shown in the App Center. Want to see the full plans and pricing table? **[Learn more.](/en-US/support/solutions/articles/stays_doc_1793219025281-how-to-connect-your-stays-account-to-claude-and-chatgpt-with-mcp)**

### **Can the AI change or delete data on its own?**

The AI only uses the tools you enabled in the credential. If the credential has only query tools, the AI doesn't change anything.

When the credential allows changes, the AI you use decides what to do, and **checking and confirming each change is your responsibility**. Always read what it's going to do before confirming.

### **Does the AI see my Stays password? Do other customers see my data?**

No. Your Stays password never goes through the AI, and credentials are stored encrypted. Each account has its own credential and its own address, so no data is shared between customers.

### **Purchasing and billing**

#### **I already have the API. Do I need to purchase the MCP?**

No. The **External API** now comes with the MCP: the **API Externa + MCP** plan costs R\$ 95/month and includes both. You don't pay for the MCP separately.

If the **\[MCP]** menu doesn't appear in your side menu, see the question **I activated the app, but the MCP menu doesn't appear. What should I do?**, under **Troubleshooting**.

#### **When does billing start?**

On your next Stays invoice.

#### **I was charged twice or a different amount from my plan. What should I do?**

If you have the **API Externa + MCP** plan, you only pay for that plan, even with the **\[MCP]** app also active. If your invoice shows a double charge or an amount different from the plan you purchased, contact our support team.

### **How do I cancel?**

1. In the **\[MCP Server]** tab, revoke the credentials you'll no longer use.
2. Go to **\[App Center]** and open your plan's app.
3. Click **\[Inactive]**.

The change takes effect on the following invoice.

### **Is there a usage limit?**

The API will have a call limit proportional to the number of listings in your account.

### **Troubleshooting**

#### **I activated the app, but the MCP menu doesn't appear. What should I do?**

The **\[MCP]** menu appears right after the app is activated, in the side menu, below **\[Settings]**, with the robot icon.

If you have the **API Externa + MCP** plan, you need **two active apps**: **\[API Externa + MCP]** and **\[MCP]**. The second one is activated automatically together with the first. If the menu doesn't appear:

1. Go to **\[App Center]** and open **\[All Available Apps]**.
2. Open the **\[MCP]** app.
3. Click **\[Active]**.

The **\[MCP]** menu appears in the side menu.

> \[!NOTE]
> **You aren't charged twice.** If you have the **API Externa + MCP** plan, you only pay for that plan, even with the **\[MCP]** app active.

The menu also disappears if the **\[MCP]** app is deactivated in the **\[App Center]**. In that case, activate it again by following the steps above. The credentials you already created stay in the **\[MCP Server]** tab.

If the menu still doesn't appear, contact our support team and tell them your plan and the activation date.

#### **The App Center only shows the API login and password. What should I do?**

The **API login and password** are for system integrations (API). They **don't** work for connecting Claude or ChatGPT. For your AI, create an **OAuth** credential in the **\[MCP]** menu, **\[MCP Server]** tab. If that menu doesn't appear, see the previous question.

#### **I didn't receive the email with the step-by-step guide. What now?**

The email arrives within 24 hours after activation. Check your spam folder. You don't need to wait for the email to connect. **[Learn more.](/en-US/support/solutions/articles/stays_doc_1793219025281-how-to-connect-your-stays-account-to-claude-and-chatgpt-with-mcp)**

#### **Where do I find the MCP server URL?**

The URL is generated when you create a credential in the **\[MCP]** menu, **\[MCP Server]** tab. It appears on the **\[Credential created]** screen, in the **\[Access URL (MCP)]** field: tap the field to copy it. Each credential has its own URL, which ends in `/mcp?clientId=` followed by the Client ID.

The address may not have "stays.net" in its name. This is normal: use exactly what the panel shows.

#### **I closed the screen without copying the URL. What now?**

* **If you saved the Client secret:** contact our support team and provide the **Client ID** to receive the URL. You don't need to create another credential.

* **If you didn't save the Client secret:** create a new credential, copy the three items from the screen and revoke the old one.

#### **I pasted the URL and got an error (e.g., "404", "Not found", "Couldn't check the server" or "Couldn't discover OAuth settings"). What should I do?**

* Use the credential's **Access URL**, copied from the Stays panel. Don't use your account address (e.g., `youraccount.stays.net`) or an address suggested by the AI. If you used another address, remove the connector and add it again with the correct URL. The credential stays the same.

* Paste the **entire** URL, without deleting the `?clientId=…` part.

* Check that you selected **OAuth** and filled in the **Client ID** and the **Client secret** in the connector's advanced settings.

#### **The AI says the credential is invalid, that it doesn't have permission, or returns a 401 error. What should I do?**

* In the **\[App Center]**, check that the **\[MCP]** app is **\[Active]**. On the **API Externa + MCP** plan, both apps must be active.

* Check that the credential hasn't been **revoked**.

* Check that the credential has the **tool** the AI tried to use. If it doesn't, edit the credential and select the tool.

* Check that the Client ID and the Client secret were copied without extra spaces.

* If the app is active and the error continues, contact our support team and provide the credential's **Client ID**. Never send the **Client secret**.

#### **I lost the Client secret. What now?**

The Client secret is shown only once and can't be recovered. Create a new credential and use the new details. Then revoke the old credential.

#### **The AI says it can't do what I asked. Why?**

The AI only uses the tools enabled in the credential. Ask it: "List the available Stays tools." If any are missing, edit the credential and select the tool. Some data or actions don't exist in the Stays API. In those cases, the MCP can't do them either.

#### **Can I change the credential's authentication type?**

No. The authentication type can't be changed after the credential is created. Create a new credential with the type you want.

### **When should I contact support?**

Contact our support team if the menu doesn't appear, if the charge is different from your plan, or if the error continues after these steps. To speed things up, provide:

* the plan you purchased (**MCP** or **API + MCP**) and the activation date;

* the AI you use (Claude, ChatGPT or another);

* the step where you got stuck, with a screenshot of the screen or the error message.

> \[!WARNING]
> **Attention:** never send the **Client secret** to support or in any chat.

Want to know what you can do with the API? **[Learn more.](/en-US/support/solutions/articles/36000531215_en_us-faq-learn-how-stays-open-api-works-and-its-functionalities)**

:::internal

### Notas editoriais preservadas — validações pendentes

Interface labels were translated by AI and still need to be checked against the Stays interface in English.

* **What is the difference between the MCP and the API? Which plan should I choose?** \[CONFIRMAR: pricing and plan availability for customers outside Brazil are not defined yet]. Meanwhile, the public text keeps the R\$ prices and says the price for the account is shown in the App Center.

* **How do I cancel?** \[CONFIRMAR: whether the credentials are revoked automatically and, on the API Externa + MCP plan, whether both apps need to be deactivated]. Meanwhile, the public text tells customers to revoke the credentials before deactivating.

* **Is there a usage limit?** \[CONFIRMAR: when the limit takes effect, what the value is, and whether it applies to usage through the MCP]. Meanwhile, the public text only says the limit will be proportional to the number of listings.

* **I activated the app, but the MCP menu does not appear:** \[CONFIRMAR: whether the menu depends on the user profile]. Meanwhile, the public text asks customers to contact support if the menu still does not appear.
  :::
