---
title: "How to set up guest inactivity in Message Center PRO"
document_id: "stays_doc_1797887666071"
slug: "how-to-set-up-guest-inactivity-in-message-center-pro"
lang: "en-US"
portal: "academy"
category: "commercial-tools"
category_id: "36000006130"
category_name: ""
subcategory: ""
subcategory_id: ""
source: ""
updated: "2026-12-22"
created: "2026-12-21"
content_hash: "3bdaf4c3f7582108cb7e6ac72d80fe5aa8980f109e19cf66d07cd7c1aaba897c"
---

# How to set up guest inactivity in Message Center PRO

Guests don't always reply right away. Meanwhile, a conversation your team already answered stays with the agent and takes up room for new conversations. With the guest inactivity rule, Message Center PRO takes these conversations away from the agent after a set time without a reply and keeps them in a separate list until the guest writes again. This way, your team only holds the conversations that need action.

> [!INFO] **Important:** the rule is part of Message Center PRO. Only administrators can change the service settings.

### **Step 1. Turn on the guest inactivity rule**

1. Go to **[Messages > Settings > Service rules]**.
2. Turn on the switch on the **Guest inactivity** card.
3. Choose **[Single time]** to use the same time for every queue, or **[Customize by queue]** to set a different time for each queue.
4. Type the **Time without a guest reply**, in minutes, or use **[−]** and **[+]** to change it in 5-minute steps.

![Guest inactivity card turned on in Service settings > Service rules, with the Single time option and the time without a guest reply in minutes](https://storage.googleapis.com/knowledge-hub-8987c.firebasestorage.app/images/73119a7e408e6889.webp)

5. Click **[Save]**.

> [!INFO] **Important:** the default time is 15 minutes. Each queue matches a reservation stage.

Done! The rule is on and applies to every active conversation in the account.

### **What happens when the guest stops replying?**

The rule only looks at conversations where the last message came from your team. If the guest doesn't reply within the set time:

- the conversation leaves the agent and has no owner;
- it moves to **Waiting for guest**, in the Inbox filters panel;
- the conversation card shows the **waiting for guest** tag;
- the conversation isn't resolved or archived;
- it no longer counts toward the agent's limit in automatic distribution.

The conversation history records that the owner was removed. The guest doesn't get any automatic message, and the agent doesn't get a notification.

![Inbox with the Waiting for guest view selected in the filters panel and the waiting for guest tag on each conversation card](https://storage.googleapis.com/knowledge-hub-8987c.firebasestorage.app/images/1a6467eac7095d4e.webp)

> [!INFO] **Important:** conversations where it's the team's turn to reply, resolved conversations and archived conversations never move to **Waiting for guest**, no matter how much time passes.

### **Where do I find inactive conversations?**

They're in **Waiting for guest**, which shows how many conversations are waiting for the guest. Inactive conversations also appear in **All**, but not in **Mine** or **Unassigned**. When there are none, the list shows 0.

### **What happens when the guest writes again?**

The conversation leaves **Waiting for guest** and goes back to its original queue, with no owner. If automatic distribution is on, the conversation follows it. If it's off, the conversation waits in **Unassigned**. It doesn't go back to the previous agent. **[Learn more.](/en-US/support/solutions/articles/stays_doc_1795032350761-how-to-set-up-the-first-reply-sla-and-automatic-distribution)**

### **What if the team writes again while the guest is silent?**

The time without a reply starts again from the new message. The conversation stays in **Waiting for guest**, with no owner.

### **What happens if I turn off the rule?**

With the rule off, the conversation stays with the agent until someone resolves or archives it, however long the guest takes to reply. The **Waiting for guest** list also disappears from the filters panel.

To turn it off, go to **[Messages > Settings > Service rules]** and turn off the switch on the **Guest inactivity** card.
