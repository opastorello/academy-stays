---
title: "How to set up the first reply SLA and automatic distribution"
document_id: "stays_doc_1795032350761"
slug: "how-to-set-up-the-first-reply-sla-and-automatic-distribution"
lang: "en-US"
portal: "academy"
category: "commercial-tools"
category_id: "36000006130"
category_name: "Ferramentas Comerciais"
subcategory: "Central de Mensagens"
subcategory_id: "36000205011"
source: ""
updated: "2026-12-01"
created: "2026-11-18"
content_hash: "c3285948ddc7946c45f0dad0f48bc9921e18071cd9f3930a41cb9ae17c2d3154"
---

# How to set up the first reply SLA and automatic distribution

Set how quickly your team should reply to guests and how new conversations are distributed. In Message Center PRO, these rules are in the **\[Settings]** tab and apply to the whole team.

> \[!INFO]
> **Important:** the **\[Settings]** tab appears when Message Center PRO is active. By default, it appears for system administrators and for the Director and Operations supervisor profiles, and you can add this permission to other profiles. **[Learn more.](/en-US/support/solutions/articles/stays_doc_1794951070316-how-to-organize-guest-service-with-inbox-pro)**

### **Step 1. Set up the first reply SLA**

1. In **\[Messages]**, open the **\[Settings]** tab.
2. Click **\[Service rules]**.
3. Turn on **\[First reply SLA]**. It comes turned off.
4. In **How to set the deadline**, select **\[Single deadline]** or **\[Customize by queue]**.
5. Keep or change the deadline in minutes. The minimum is 1 minute.
6. Click **\[Save]**.

<!-- ARTICLE_VIDEO:eyJhc3NldElkIjoiYXZfMGNlMDczODRhNmJiM2FkNDJiZDNjN2UyMTRhYjM0NzIiLCJ0aXRsZSI6IkhvdyB0byBzZXQgdXAgdGhlIFNMQSBhbmQgYXV0b21hdGljIGRpc3RyaWJ1dGlvbiIsImxhbmciOiJlbi1VUyIsImNhcHRpb25JZCI6ImFjXzg0MzgxYjdiZDNlNDljMDU1YjYyNjVkMzYyNWYyZTUxIn0 -->

Done! Conversations now show the reply deadline:

* **no alert** while they are within the deadline;

* **yellow** in the last 25% of the deadline;

* **red** after the deadline passes.

When you turn on the SLA, the deadline is prefilled with your team's current average first reply time, marked as **default**. You can keep this deadline or change it.

When you change the deadline, the change only applies to new waits. If a conversation was already waiting for a reply before you turned on the SLA, it only gets a deadline with the guest's next message.

> \[!INFO]
> **Important:** the deadline counts all 24 hours of the day, including outside business hours.

What stops the clock:

* a reply from a team member;

* a full reply from the AI Agent in Autopilot. It counts toward the account SLA just like a reply from a person.

What does not stop the clock:

* automated messages, such as the check-in reminder and the review request;

* the holding message the AI Agent sends when it transfers the conversation to the team. The conversation stays in **Your turn**.

### **Step 2. Set up automatic distribution**

1. In the **\[Service rules]** tab, turn on **\[Automatic distribution]**.
2. If you want, set the **\[Limit per agent]**.
3. Click **\[Save]**.

Done! Each new conversation goes to the **Online** person with the fewest open conversations.

Only people who are **Online** receive conversations from the distribution. People with the **Busy** or **Away** status do not receive new conversations, but they keep the conversations that are already theirs.

When nobody is Online or everyone has reached the limit per agent, the conversation waits in the queue. It is distributed when someone goes Online or has room. Stays checks the queue every 5 minutes, and the conversations that have waited the longest go first.

How distribution handles each conversation:

* a resolved conversation that reopens because the guest wrote again comes back without an owner and enters the distribution;

* a conversation that someone assigns or removes from a person by hand is never redistributed on its own;

* conversations that already existed before you turned on distribution are not redistributed;

* when you turn off distribution, the conversations waiting in the queue stop waiting, and assigned conversations stay with their owners.

### **Where can you see the connected channels?**

In the **\[Settings]** tab, click **\[Channels]**. The screen shows the channels in two groups:

* **Your channels:** the connected WhatsApp numbers, with the **\[Manage]** button;

* **Other channels:** Airbnb, Booking.com, Expedia and the website. They are connected outside this screen, and here you only follow their status.

> \[!INFO]
> **Important:** only administrators can connect or disconnect channels.
