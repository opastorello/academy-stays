---
title: "Precautions and best practices when using the Stays MCP"
document_id: "stays_doc_1793219049517"
slug: "precautions-and-best-practices-when-using-the-stays-mcp"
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
content_hash: "b2e1136a4ec3489cfb31d14d54cc94dd68a9b697229b0ae88e3ba88c3376471f"
---

# Precautions and best practices when using the Stays MCP

The MCP gives your AI access to your Stays account data. With a few simple precautions, you use this access safely and avoid changes you didn't want.

### 1. Start with queries only

Create your first credential as **read-only**. In the **\[Tools]** list, select only the tools whose names start with **get\_** or **list\_**. Leave out everything that creates, changes, deletes or sends.

\[!WARNING]**Attention:** the **\[All tools]** option also enables the tools that change data, including the ones released later. Use it only on an administrator credential, held by few people.

When you need the AI to change something, create **another** credential with only the tools for that task. E.g.: a credential to adjust prices in the calendar.

### 2. One credential for each use

* Create separate credentials per person, per team or per automation. That way, revoking one does not affect the others.

* Give them clear names that say what the credential is for. E.g.: *Front desk — check-ins (read-only)*.

* When someone leaves the team or a project ends, **revoke** the credential that person or project used.

### 3. Treat the credential like a password

* **Never share** the **Client secret**, not even with Stays support. It is what protects the access.

* The **Client ID** identifies your credential. If you contact our support team about a connection error, we may ask for it to find the credential. If no one asked for it, you don't need to send it.

* If the credential uses **\[Open (no authentication)]** mode, do not send the URL to anyone: in this mode, it works like a password.

* Store the **Client secret** in a password vault. It is shown only once.

* If you think the credential has leaked, **revoke it immediately** and create another one.

* Your Stays password is **never** used in the MCP. If an AI or a person asks for your password to set up the MCP, do not give it.

### 4. Do not use Open mode to connect your AI

In **\[Open (no authentication)]** mode, the URL is the only secret: anyone who has the URL can use the credential. To connect your AI, always use an **OAuth** credential.

### 5. The AI can make mistakes: check before you act

The AI reads real data from your account, but it can misunderstand the question, pick the wrong period or add things up incorrectly.

* Always state the period and the property in your question.

* Ask the AI to show where it got each number.

* Check in the Stays dashboard the numbers you will use to decide something, such as pricing, owner payouts or month-end closing.

### 6. Before any change, read what the AI is going to do

When the credential allows changing data, the AI you use is the one that decides what to do. The AI usually asks for your confirmation first. **Checking and confirming each change is your responsibility.**

* Read the entire confirmation request: which property, which dates, which amount.

* Do not confirm several changes at once without reviewing them one by one.

* If the AI does not ask for confirmation, stop the conversation and review the tools enabled in the credential.

### 7. Your data goes to the AI you chose

The answers are put together by the company behind the AI you use (for example, Anthropic, for Claude, or OpenAI, for ChatGPT). The data the AI looks up in your account passes through it and follows that company's privacy rules.

* Read your AI's terms and privacy settings. E.g.: whether conversations can be used to train models.

* Ask only for the **guest personal data** you need (phone, email, ID document). Remember that this data is protected by the LGPD.

* For team use, prefer business AI accounts over personal accounts.

### 8. Monitor usage

The **\[Logs]** tab in the **\[MCP]** menu records credential usage. Take a look from time to time, especially at credentials that can change data.

### 9. Be careful with ready-made prompts from the internet

Instructions copied from the internet can ask the AI to change or delete data. Read what the prompt asks for before pasting it, especially when the credential allows changes.

### See also

* [How to connect your Stays account to Claude and ChatGPT with MCP](/en-US/support/solutions/articles/stays_doc_1793219025281-how-to-connect-your-stays-account-to-claude-and-chatgpt-with-mcp)

* [MCP frequently asked questions and troubleshooting](/en-US/support/solutions/articles/stays_doc_1793219091242-faq-stays-mcp-frequently-asked-questions-and-troubleshooting)

:::internal

### Notas editoriais preservadas — validações pendentes

Interface labels were translated by AI and still need to be checked against the Stays interface in English.

* **Section 4 (Open mode):** \[CONFIRMAR: keep or remove from the public article the use of Open mode for public, controlled access]. Text removed from the visible article on October 29, 2026: "This mode exists only for public, controlled access, such as an assistant that answers guests. In that case, enable the minimum number of tools, read-only."

* **Section 7 (data and LGPD):** Stays' official position on data passing through the AI provider (LGPD) is with the legal team. Published on Oct 29, 2026 with the facts only, by Amanda's decision; review this section when the position is out.

* **Section 8 (Monitor usage):** \[CONFIRMAR: what the Logs tab shows and how long it is kept]. Meanwhile, the text only says the tab records credential usage.
  :::
