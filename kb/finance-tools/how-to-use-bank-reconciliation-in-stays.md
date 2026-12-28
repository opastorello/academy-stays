---
title: "How to use Bank Reconciliation in Stays?"
document_id: "stays_doc_1795788912654"
slug: "how-to-use-bank-reconciliation-in-stays"
lang: "en-US"
portal: "academy"
category: "finance-tools"
category_id: "36000006714"
category_name: "Ferramentas Financeiras"
subcategory: "Conciliação Bancária e Auditoria"
subcategory_id: "36000214948"
source: ""
updated: "2026-12-14"
created: "2026-11-27"
content_hash: "41fda170dd686219a0b87469d2ce03faa057b886d92e4291bff08433c4f9e58c"
---

# How to use Bank Reconciliation in Stays?

With Bank Reconciliation, you check whether each credit that reached your bank account matches a payout from Airbnb, Booking.com or a direct reservation. You import the bank statement, Stays links the payouts it recognizes on its own, and you handle the rest on the same screen. The result is a faster month-end close and a list of the reservations whose payout has not arrived yet.

> [!INFO]
> **Important:** Bank Reconciliation is available to the companies in the pilot. You can find the app in **[App Center > Bank Reconciliation]**.

### **What do you need to get started?**

- the bank account statement as an **OFX** file, exported from your bank's online banking;
- access to **[Finance]** in Stays;
- the reservations and channel commissions recorded in Stays, so Stays can calculate the amount each channel should pay out.

You don't need to register the bank account first. Stays identifies the account from the OFX file itself.

Not sure how to export the OFX statement from your bank? See the **Frequently asked questions** at the end of this article.

> [!INFO]
> **Important:** Bank Reconciliation works only with the statement credits. Debits, such as bank fees and expense payments, are counted during the import but are not reconciled.

### **Step 1. Import the bank statement**

1. Export the statement for the period in OFX format from your bank's online banking.
2. Go to **[App Center > Bank Reconciliation]**.
3. Click **[Import OFX]**.
4. Click **[Click to pick the file]** and choose the OFX file. If you prefer, drag the file into the window.

![OFX statement upload window with a file selected and the Import statement button](https://storage.googleapis.com/knowledge-hub-8987c.firebasestorage.app/images/937784e9b221b948.webp)

5. Click **[Import statement]**.
6. Wait for the import and the automatic reconciliation. The window stays open until both stages are finished.

![Import summary with the number of transactions, credits and debits and the statement period](https://storage.googleapis.com/knowledge-hub-8987c.firebasestorage.app/images/f4dc0a3d79887efa.webp)

Done! The statement was imported, and the account from the file is already selected in the **[Account]** field.

Right after the import, Stays looks for the payout of each credit. Meanwhile, the notice **Automatic reconciliation in progress** appears and the screen is locked for everyone on your team, so no one changes the same credits at the same time.

> [!INFO]
> **Important:** you can import statements with overlapping periods. Repeated entries are ignored and appear in the summary as duplicates.

### **Step 2. Choose the account and the period**

1. Select the bank account in the **[Account]** field.
2. Select the dates in the **[Period]** field.
3. Click **[Refresh]**.

Done! All tabs now show the data for the selected account and period.

### **Step 3. Track the results on the Dashboard**

On the **[Dashboard]** tab, you see how much of the period is already reconciled:

- the cards show the amount and number of credits that are pending, to validate and reconciled;
- the **Current reconciliation status** chart shows the reconciled percentage;
- the **Reconciliation status by period** chart shows the trend, grouped by 7 days, 15 days or month;
- the **Pending reservations** card shows the amount the channels still have to pay out.

![Dashboard with the pending, to validate and reconciled cards and the donut chart](https://storage.googleapis.com/knowledge-hub-8987c.firebasestorage.app/images/606b20a6794d2fc0.webp)

### **Step 4. Understand the status of each credit**

On the **[Receivables reconciliation]** tab, each statement credit appears with a status:

- **Unlinked**: no reservation or payout has been linked to the credit;
- **Partial**: there are linked reservations, but the sum does not cover the credit amount;
- **To validate**: the linked amount matches the credit and only your confirmation is missing;
- **Reconciled**: the credit was validated and is closed.

Use the **[Pending]**, **[To validate]** and **[Reconciled]** filters to split the list. In the search field, search by code, amount or status.

![List of pending credits on the Receivables reconciliation tab with the Unlinked status](https://storage.googleapis.com/knowledge-hub-8987c.firebasestorage.app/images/7962a4bca8c5017f.webp)

### **Step 5. Validate the payouts Stays found**

When the amount and date of a credit match a payout from Airbnb or Booking.com, Stays links the payout to the credit and the status becomes **To validate**.

1. Click the credit to see the details.
2. Check the channel payout under **Batch** and the reservations it includes under **Reservations**.

3. Click **[Validate]**.

Done! The credit is now **Reconciled**.

To validate several credits at once, select the **[To validate]** filter and click **[Validate items]**.

> [!INFO]
> **Important:** if the payout was linked to the wrong credit, click **[Remove batch]**. The credit goes back to **Unlinked** and you can link it manually.

### **Step 6. Link reservations manually**

Use this path for Pix payments and transfers from direct reservations, or when Stays did not find the payout.

1. Click the credit that is **Unlinked** or **Partial**.

![Unlinked credit opened, with the transaction amount, the Linked total, the Difference and the Link reservations, Link accommodation and Manual adjustment buttons](https://storage.googleapis.com/knowledge-hub-8987c.firebasestorage.app/images/84cf96561ca96227.webp)

2. Click **[Link reservations]**.
3. Check the reservation under **Candidate reservations**. The reservations tagged **suggested** are the most likely ones.
4. If the reservation is not on the list, type at least 3 letters or numbers in **Search another reservation**: reservation code, channel code or guest name.
5. Check the amount of each reservation and change it to the amount that reached the statement, if needed.

![Link reservations window with a candidate reservation checked and the Selected total](https://storage.googleapis.com/knowledge-hub-8987c.firebasestorage.app/images/9f0433c1b6f6e360.webp)

6. Click **[Confirm link]**.
7. Click **[Validate]** when the status changes to **To validate**.

Done! The credit is reconciled with the chosen reservations.

### **Step 7. Resolve amount differences**

When the credit amount is different from the sum of the reservations, for example because of a channel fee, record a manual adjustment.

1. Click the credit with the **Partial** status.
2. Click **[Manual adjustment]**.
3. Fill out the **[Amount in R$ (use − for debit)]** field with the difference. Use the minus sign when the bank received less than expected.
4. Fill out the **[Description]** field with the reason for the difference.

![Manual adjustment window filled out with a negative amount and the description](https://storage.googleapis.com/knowledge-hub-8987c.firebasestorage.app/images/2f528f00182f0f3f.webp)

5. Click **[Insert adjustment]**.
6. Click **[Validate]**.

Done! The credit is reconciled and the adjustment is recorded in **[History]**.

To correct an adjustment, open the credit and click **[Edit]** on the adjustment line, in the **Adjustments** section.

### **Step 8. Link a credit to a listing**

Use this path for a credit that is not from a reservation, such as a Pix payment from the owner to cover maintenance.

1. Click the credit.
2. Click **[Link accommodation]**.
3. Search for the listing by name in the **[Accommodation]** field.
4. Fill out the **[Amount]** and **[Description]** fields.

![Link accommodation window with the listing, amount and description filled out](https://storage.googleapis.com/knowledge-hub-8987c.firebasestorage.app/images/3b6ed3886832498f.webp)

5. Click **[Confirm link]**.
6. Click **[Validate]**.

Done! The credit is reconciled with the listing.

### **Step 9. Correct a reconciliation that was already validated**

1. Select the **[Reconciled]** filter.
2. Click the credit.
3. Click **[Reopen]**.

Done! The credit is open for editing again. Correct the links and validate it again.

### **Step 10. Follow up on payouts that did not arrive**

The **[Pending reservations]** tab shows the reservations with checkout in the last 30 days that no payout in the statement covers. The list is sorted by amount and delay.

1. Go to the **[Pending reservations]** tab.
2. Select the reservations you want to follow up on.
3. Click **[Charge sales channel]**.
4. Click **[Copy text]** and send the message to the channel from your email.

![Charge sales channel window with the email text ready to copy](https://storage.googleapis.com/knowledge-hub-8987c.firebasestorage.app/images/72d9fa6e3a5ab01c.webp)

5. Click **[Mark as charged]**.

Done! The reservations moved to the **[Charged]** tab.

If you prefer to wait a few more days, click **[Postpone reminder]**. The reservation moves to the **[Postponed]** tab and stays there until you undo the mark. To send a reservation back to the **[Pending]** tab, click **[Undo]**.

> [!INFO]
> **Important:** the expected amount is the reservation total minus the commission recorded on it. When the reservation has no commission recorded, the amount shown is the reservation total.

### **Step 11. Export the report for your accountant**

The **[Reports]** tab shows only reconciliations that were already validated, one line per reservation, with cost center and category.

1. Go to the **[Reports]** tab.
2. Filter by **[Cost center]** and **[Category]**, if needed.
3. Click **[Filters]** to choose the order and the columns of the table.
4. Click **[Export]**.
5. Choose the **[Report CSV]**, **[Kamino]** or **[Granatum]** template.

![Export report window with the Report CSV, Kamino and Granatum templates](https://storage.googleapis.com/knowledge-hub-8987c.firebasestorage.app/images/c269e14f0a7abebf.webp)

6. Click **[Configure mapping]** to tell how your system names each account, channel and category, if you chose Kamino or Granatum.
7. Click **[Export]**.

Done! The file was downloaded to your computer.

> [!INFO]
> **Important:** the **[Integration (coming soon)]** button does not send data to other systems yet. It records your interest so we can let you know when the integration is available.

### **Step 12. Check the history**

The **[History]** tab records everything done in the reconciliation, by Stays and by each person on your team.

- **[Actions taken]**: lists each action with date, time and author, with an **[Author]** filter, search and CSV export;
- **[OFX imports]**: lists the imported files, with the number of movements and reconciled credits.

![History tab with the list of actions taken, the search and the Filters button](https://storage.googleapis.com/knowledge-hub-8987c.firebasestorage.app/images/c9ad5a60acd523cc.webp)

To also see the automatic actions, turn on **[Show system actions]**.

> [!WARNING]
> **Attention:** you can only remove an imported statement that has no reconciled credits yet. If the wrong file already has reconciliations, reopen each credit and remove the links first.

### **Frequently asked questions**

#### **Which statement formats can I import?**

Only **OFX** files. Most banks offer this format in the statement export option of their online banking. PDF, CSV and spreadsheet files are not accepted.

#### **How do I export the statement as OFX from my bank?**

The path changes from one bank to another, but it is usually this:

1. Go to the online banking of the company account, preferably on a computer.
2. Open the checking account statement.
3. Select the period you want to reconcile.
4. Choose to export or save it in **OFX** format. Some banks call this option **Money** or **Quicken**.

If you can't find the option, your bank's account manager or support team can tell you where it is. Then import the file as in **Step 1**.

#### **Do all banks export the statement as OFX?**

Most banks offer OFX, including digital banks. In some, the option exists only in online banking on a computer, or the file arrives by email after you request it in the bank's app. If your bank does not offer OFX, the account cannot be imported.

#### **Do I need to register the bank or the bank account in Stays?**

No. Stays identifies the bank, branch and account from the OFX file itself. Each imported account appears as an option in the **[Account]** field. The bank doesn't need to be registered as a payment channel either: the Stays **payment channels**, such as Pagar.me and Mercado Pago, are used to charge the guest and are not part of Bank Reconciliation.

#### **Can I import the same statement twice?**

The same file is not imported again: Stays shows the date it was already imported. If you import another file with repeated days, the repeated entries are ignored.

#### **Why wasn't a credit linked automatically?**

Stays only links automatically when it is certain. This happens when the credit amount equals the channel payout and the credit arrived up to 1 day before or up to 2 days after the payout date. If 2 payouts fit the same credit, or if the credit comes from a direct reservation, link it as shown in **Step 6**.

#### **Which channels are linked automatically?**

For now, Airbnb and Booking.com. Direct reservations, Pix payments and transfers are linked manually.

#### **I made a mistake in a reconciliation. How do I undo it?**

It depends on where you are:

- credit already validated: click **[Reopen]**;
- payout linked to the wrong credit: click **[Remove batch]**;
- reservation or listing linked by mistake: in the credit's **Adjustments** section, click **[Remove]** on the link line;
- wrong adjustment: in the credit's **Adjustments** section, click **[Edit]** or **[Remove]**.

All corrections are recorded in **[History]**.

#### **Why is the screen locked?**

The automatic reconciliation is running after an import. The screen is locked for everyone on the team until it ends, to prevent two people from changing the same credit. The window shows the progress and the elapsed time.

#### **Are the statement debits reconciled too?**

No. Bank Reconciliation works with incoming payments. Fees, bank slips and other outgoing payments appear only in the count of the import summary.

#### **Why does a Booking.com reservation appear in Pending reservations if the guest paid directly?**

When your company charges the guest, for example with a virtual card, there is no Booking.com payout in the statement. In this case, click **[Postpone reminder]** to remove the reservation from the pending list.

:::internal
### **For the support team: how to diagnose the most common cases**

#### **The statement does not import**

The error title is **The statement could not be imported**. The message below it gives the cause (server messages appear only in Portuguese, even with Stays in another language):

- **Arquivo vazio** (empty file): the downloaded file is empty; ask the customer to export it again;
- **Arquivo não parece ser OFX** (file does not look like OFX): the file is not OFX (renamed PDF, CSV or spreadsheet files don't work); ask for an OFX export;
- **Transação sem FITID, TRNAMT ou DTPOSTED** (transaction missing a field): the bank file is incomplete; ask for a new export and, if it happens again, escalate with the file attached;
- **Este arquivo já foi importado em…** (already imported on…): the same file is already in the base; check **[History > OFX imports]**.

There is no defined size limit.

#### **The credit was not linked automatically**

Check, in this order:

1. Check whether the credit comes from a channel with automatic linking (for now, Airbnb and Booking.com). Pix and direct reservations are always manual.
2. Compare the credit amount with the payout net amount. The tolerance is R$ 0.01.
3. Compare the dates. The credit must arrive between 1 day before and 2 days after the payout payment.
4. Check whether the statement description mentions a channel different from the payout's. In that case, no link is made.
5. Check whether another credit or another payout has the same amount in the period. When there is ambiguity, Stays suggests nothing.

If everything matches and there is still no link, confirm that the customer's environment already receives channel payouts through the Stays API. Without that source, no credit is linked automatically.

#### **There is an amount difference**

The difference appears in the credit's **Difference** field. The most common causes are a channel fee, a wrong commission recorded on the reservation, or a payout that groups reservations from different periods. Tell the customer to record a **[Manual adjustment]** describing the reason. If the expected amount in **[Pending reservations]** is wrong, check the commission recorded on the reservation: the tag next to the amount says whether it was **reported**, **estimated**, is the **reservation total** or was **adjusted by the operator**.

#### **The customer wants to undo something**

Use the FAQ **I made a mistake in a reconciliation. How do I undo it?**. To remove a statement imported by mistake, the remove button in **[History > OFX imports]** is only active when the statement has no reconciliations. Removal archives the statement instead of deleting it: the record stays in the history.

#### **Who did what**

Use **[History > Actions taken]** with the **[Author]** filter. The author appears as "user" when the name cannot be read: deactivated user, Stays team, or actions before 10/28/2026.

#### **When to escalate to the product team**

- import error that repeats with a newly exported OFX file;
- screen locked on **Automatic reconciliation in progress** without the saved links counter moving;
- no credit linked automatically after going through the 5 items above;
- credits or reservations that disappear from the list with no action recorded in **[History]**;
- Kamino or Granatum export rejected by the customer's system;
- customer's bank that does not export the statement as OFX (include the bank name).

When escalating, send the customer name, the account and period, the OFX file (for import errors) and a screenshot.
:::
