---
title: "How to connect your Stays account to Claude and ChatGPT with MCP"
document_id: "stays_doc_1793219025281"
slug: "how-to-connect-your-stays-account-to-claude-and-chatgpt-with-mcp"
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
content_hash: "b02ae12c7bfa34112e8b76d620344522cfad5b2128fa95d0c89b5313124f58b3"
---

# How to connect your Stays account to Claude and ChatGPT with MCP

The **Stays MCP** connects your account data to the AI you already use, like **Claude** and **ChatGPT**. Once connected, you ask questions the way you would say them, and the AI looks up reservations, occupancy, prices and financials directly in your account, at the moment you ask.

> \[!NOTE]
> **The MCP is not a Stays AI.** It's the bridge between your account and the AI you chose. To use it, you need an account on Claude, ChatGPT or another compatible tool.

### **What you can do**

Some example questions:

* "What check-ins do I have tomorrow? I want the name, listing and time."

* "What was my occupancy rate in July, listing by listing?"

* "How much did I earn this month compared to the same month last year?"

* "Which listings have no reservations in the next 15 days?"

* "Make a chart of my revenue month by month this year."

The MCP gives access to the Stays API tools in 9 areas: reservations and guests, listings and accommodations, catalogs and translations, listing settings, financials, pricing and calendar, messages, reviews, and others. Some tools only read data. Others create or change data. **You choose which ones the AI can use.**

### **Plans and pricing**

| Plan          | App in the App Center | Monthly price | Best for                                                                                                          |
| ------------- | --------------------- | ------------- | ----------------------------------------------------------------------------------------------------------------- |
| **MCP**       | **MCP**               | R\$ 57        | Using AI in your day-to-day operations, without coding                                                            |
| **API + MCP** | **API Externa + MCP** | R\$ 95        | Using AI and also integrating Stays with a website, BI, ERP or automations (requires a technical team or partner) |

> \[!NOTE]
> **Promotional launch prices, subject to change.** The price for your account is shown in the App Center. The charge is added to your next Stays invoice.

**Already have the External API?** It now comes with the MCP. The **API Externa + MCP** plan includes both, and you don't pay for the MCP separately. Want to know what you can do with the API? **[Learn more.](/en-US/support/solutions/articles/36000531215_en_us-faq-learn-how-stays-open-api-works-and-its-functionalities)**

### **Before you start**

You'll need:

* a Stays user with access to the **\[App Center]**;

* a Claude or ChatGPT account on a plan that allows custom connectors. Check the help center for [Claude](https://support.claude.com/en/articles/11175166-get-started-with-custom-connectors-using-remote-mcp) and [ChatGPT](https://help.openai.com/en/articles/12584461-connecting-custom-mcp-servers-in-chatgpt);

* a password manager to store the **Client secret**.

### **1. Activate the app in the App Center**

1. Go to the **\[App Center]** menu and open **\[All Available Apps]**.
2. In the **\[Stays API]** category, click your plan's app: **\[MCP]** or **\[API Externa + MCP]**.
3. In **\[App information]**, check the description and the monthly price.
4. Click **\[Active]**.

Right after activation, the **\[MCP]** menu appears in the side menu, below **\[Settings]**, with a robot icon. Within 24 hours, you also receive a confirmation email with the step-by-step guide and an activation prompt.

> \[!NOTE]
> **On the API Externa + MCP plan, both apps must be active:** **\[API Externa + MCP]** and **\[MCP]**. The second one is activated automatically. If the **\[MCP]** menu doesn't appear, go back to the **\[App Center]**, open the **\[MCP]** app and click **\[Active]**. You aren't charged twice: you only pay for the API Externa + MCP plan.

### **2. Create a credential**

The credential is the key your AI uses to access your account. Each credential has its own access. For example, you can have one just for queries and another for the reservations team.

1. In the side menu, open **\[MCP]** and then the **\[MCP Server]** tab.
2. Click **\[Create first credential]** or, if you already have one, **\[New credential]**.
3. In **\[Name]**, enter a name that's easy to recognize. E.g.: *AI assistant — read-only*.
4. In **\[Authentication]**, select **\[OAuth (client ID + secret)]**. This is the mode Claude and ChatGPT use.
5. In **\[Tools]**, select what the AI can do. To start with queries only, use the search and select only the tools whose names start with **get\_** or **list\_**.
6. Click **\[Create credential]**.
7. On the **\[Credential created]** screen, tap each field to copy the 3 items:
   * **\[Access URL (MCP)]**: address you will paste into your AI, which ends in `/mcp?clientId=` followed by your Client ID;
   * **\[Client ID]**: code that identifies the credential and starts with `mcp_`;
   * **\[Client secret]**: the credential's password.
8. Store the 3 items in your password manager.
9. Click **\[Finish]**.

> \[!WARNING]
> **Attention:**
>
> * For read-only access, don't select **\[All tools]**. This option also enables the tools that create and change data, including the ones released later.
>
> * The **Client secret** is shown only once. If you lose it, you'll need to create a new credential.
>
> * Copy the **Access URL** too before leaving the screen. The address may not have "stays.net" in its name. This is normal: use exactly what the panel shows.
>
> * Don't use **\[Open (no authentication)]** mode to connect your AI. In this mode, anyone who has the URL can use the credential.

### **3. Connect to Claude**

1. In Claude, open **\[Customize] > \[Connectors]** and click **\[Add custom connector]**.
2. In **\[Name]**, enter *Stays*.
3. In **\[URL]**, paste the entire **Access URL**, exactly as shown on the **\[Credential created]** screen. Don't type the address or use one suggested by the AI.
4. Open **\[Advanced settings]** and fill in **\[OAuth Client ID]** and **\[OAuth Client Secret]**.
5. Click **\[Add]** and then **\[Connect]**.

Authorization is completed automatically.

> \[!WARNING]
> **Attention:** in the **\[URL]** field, don't use your account address (e.g., `youraccount.stays.net`) and don't delete the `?clientId=…` part at the end.

> \[!NOTE]
> **On Claude Team or Enterprise**, the organization owner adds the connector in **\[Organization settings] > \[Connectors]**. Then each person connects their own access in **\[Customize] > \[Connectors]**.

### **4. Connect to ChatGPT**

In ChatGPT, connecting your own MCP server depends on your plan. Today, the feature is available on business plans, and the workspace administrator adds it. Check the [OpenAI help center](https://help.openai.com/en/articles/12584461-connecting-custom-mcp-servers-in-chatgpt) to see if your plan allows it.

1. In ChatGPT, on the web version, open **\[Plugins]**.
2. Click **\[+]** and then **\[Add custom MCP server]**.
3. In **\[Name]**, enter *Stays*.
4. In **\[Connection]**, paste the entire **Access URL**, the same one you copied from the **\[Credential created]** screen.
5. For authentication, select **OAuth** and fill in the **Client ID** and the **Client secret**.
6. Read the risk warning, check the confirmation box and click **\[Create]**.

> \[!NOTE]
> Claude and ChatGPT change their menu names from time to time. If you can't find an option, search for "connector" or "MCP" in your AI's settings.

### **Other tools: Claude Code, Cursor and VS Code**

Tools configured through a file use the same **Access URL** and send the Client ID and the Client secret in the authorization header. This option is recommended if you have a technical team. Example:

```json
{
  "mcpServers": {
    "stays": {
      "type": "streamable-http",
      "url": "<Access URL>",
      "headers": { "Authorization": "Basic <base64 of clientId:clientSecret>" }
    }
  }
}
```

### **5. Test the connectio**n

In a new conversation, with the Stays connector active, ask:

1. "List the available Stays tools."
2. "What check-ins do I have tomorrow?"

If the AI lists only the tools you selected and answers with data from your account, the connection is ready.

### **Would you rather have the AI set it up for you?**

The confirmation email includes a **ready-made instruction**, which is also on the [launch page](https://cloud.email.stays.net/api-mcp#prompt). If your AI has access to your browser, paste the instruction into the conversation. It creates a read-only OAuth credential and turns on the connector. Your part is to log in, if the screen asks you to.

> \[!WARNING]
> **Attention:** before confirming, check the list of tools the AI selected. Never type your Stays password into the conversation with the AI.

### **Practical example: get tomorrow's operation ready**

1. Start with the day's list:

   > "What check-ins do I have tomorrow? I want the guest name, listing and arrival time, in a table."
2. Ask for the format you need:

   > "Make a list by listing, sorted by time, so I can send it to the cleaning team."
3. Check: open one or two reservations in the Stays dashboard and see if the data matches.

**Another example: month-end closing**

1. "What was my occupancy rate in September, listing by listing?"
2. "Which listings were below 50%?"
3. "Make a chart of my revenue month by month this year."

**Tips for asking good questions**

* Always state the **period** ("in September", "in the next 15 days").

* Refer to the listing by the **name that appears in Stays**.

* Ask for the response **format**: table, list or chart.

* Ask the AI to **say where it got** each number, and check the ones you use for decisions.

Want more ideas? See the [Stays prompt library](https://cloud.email.stays.net/biblioteca-prompts).

### **Edit, revoke and monitor usage**

* **Edit:** in the credentials list, hover over the credential and click **\[Edit]**. You can change the name and the tools. The authentication type can't be changed after the credential is created.

* **Revoke:** in **\[Edit]**, click **\[Revoke credential]** and confirm in **\[Confirm revocation]**. Access is cut off immediately, and this can't be undone. To use it again, create a new credential.

* **Monitor:** the **\[Logs]** tab records credential usage.

### **Usage limits**

The API will have a call limit proportional to the number of listings in your account.

### **Billing and cancellation**

* Billing is monthly and is added to your next Stays invoice.

* Before canceling, revoke the credentials you'll no longer use.

* To cancel, go to **\[App Center]**, open your plan's app and click **\[Inactive]**. The change takes effect on the following invoice.

Have other questions or an error when connecting? **[Learn more.](/en-US/support/solutions/articles/stays_doc_1793219091242-faq-stays-mcp-frequently-asked-questions-and-troubleshooting)**

:::internal

### Notas editoriais preservadas — validações pendentes

Interface labels were translated by AI and still need to be checked against the Stays interface in English.

The landing page (read on October 28, 2026) mentions 78 actions that create, change or remove data. Deletion works through the MCP when the credential has the tool (confirmed by Product on December 2, 2026); the 403 error from the beta no longer applies. Deletion cannot be undone, and deleting a reservation is refused if there is a recorded payment or a forwarding to the owner. The public text still only mentions creating and changing data.

Source of the prices: Amanda's announcement in #product-releases (October 27, 2026) and the landing page (read on October 28, 2026). Review this table when the promotion ends. The MCP at no separate cost for customers who already have the API is a permanent rule (Amanda, October 28, 2026). Until October 27, 2026, the app for the MCP-only plan was called **MCP Servidor** in the App Center; customers may still use that name.

Inside the MCP app there are no role-based permissions: anyone who accesses the app sees and uses both tabs, including credential creation (product rule). What still needs to be confirmed is who sees the App Center and the menu in the dashboard.

As of October 27, 2026, the limit was not yet enforced (supporting artifact). The communication announces the limit in advance so customers are not caught by surprise.

Resolved on October 29, 2026 (Amanda): AI plans and paths per the official help centers checked on October 28. Claude accepts custom connectors on all plans (Free with 1 connector); ChatGPT, only on the Business and Enterprise/Edu plans, created by an admin. The old ChatGPT path (Apps & Connectors, with developer mode) became a legacy flow. Without `offline_access` in OAuth, ChatGPT may lose access when the authorization expires: point for the technical team to evaluate. The Airbnb vs Booking question was removed from the practical example because it was not tested. Video and webinar do not exist yet.

Pending items, by section:

* **Plans and pricing:** \[CONFIRMAR: pricing and plan availability for customers outside Brazil are not defined yet]. Meanwhile, the public text keeps the R\$ prices and says the price for the account is shown in the App Center.

* **Before you start:** \[CONFIRMAR: which user profile sees the App Center and the MCP menu]. Meanwhile, the public text only asks for a user with access to the App Center.

* **Edit, revoke and monitor usage (Logs):** \[CONFIRMAR: what is shown and for how long]. Meanwhile, the public text only says the Logs tab records credential usage.

* **Usage limits:** \[CONFIRMAR: when it takes effect, what the limit is, and whether it applies to the MCP]

* **Billing and cancellation:** \[CONFIRMAR: whether deactivating the app revokes the credentials automatically and, on the API Externa + MCP plan, whether both apps need to be deactivated]. Meanwhile, the public text tells customers to revoke the credentials they will no longer use before deactivating.

UX writing review (PROD-1933, November 16, 2026): the launch page is still linked in "Would you rather have the AI set it up for you?"; it left the "See also" list, which was replaced by "Learn more." links.
:::
