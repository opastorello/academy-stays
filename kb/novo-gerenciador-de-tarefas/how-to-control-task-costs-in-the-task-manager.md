---
title: "How to control task costs in the Task Manager"
document_id: "stays_doc_1795461619847"
slug: "how-to-control-task-costs-in-the-task-manager"
lang: "en-US"
portal: "academy"
category: "novo-gerenciador-de-tarefas"
category_id: "stays_cat_1795006284171"
category_name: "Novo Gerenciador de Tarefas"
subcategory: "Guia de uso da ferramenta"
subcategory_id: "stays_cat_1795006430910"
source: ""
updated: "2026-12-16"
created: "2026-11-23"
content_hash: "db9d68bf87fddcd9195a003a9d6419a21bc7c2284df13ec2f1d4a316b1a684ce"
---

# How to control task costs in the Task Manager

With Task Manager costs, you know how much each task cost, approve your team's extra expenses in one place and export everything at the end of the month to pay your team, post it in your finances and report to the owner.

> \[!INFO]
> **Important:** the amount for each task type is defined in the cost table, in the Task Manager **\[Settings]**. **[Learn more.](/en-US/support/solutions/articles/stays_doc_1795461471004)**

### **What costs can a task have?**

Each task can have two types of cost:

* **Task cost**: the amount paid for performing the service, which comes from the cost table and is already approved;

* **Extra cost**: an additional expense, such as supplies, a repair or an item replacement, that waits for your approval.

> \[!INFO]
> **Important:** the task cost is what your company pays for the service to be done. It can use the amount of a listing fee, but it does not change the fee charged to the guest, which stays set up on the listing.

### **Where does the task cost come from?**

The task uses the most specific amount available, in this order:

* **Manual adjustment**: the amount you changed in the task itself;

* **Listing adjustment**: the amount set for that listing in the cost table;

* **Task type default**: the default amount for the task type in the cost table.

When the task type uses a listing fee, the listing adjustment is the fee amount on the listing, and the task type default is the fee's global value. **[Learn more.](/en-US/support/solutions/articles/stays_doc_1795461471004)**

In maintenance tickets performed by a supplier, the cost comes from the chosen **Ticket quote**. **[Learn more.](/en-US/support/solutions/articles/stays_doc_1795461598484)**

### **Step 1. Check the cost in the task**

1. Open the task on the **\[Board]**.
2. Click the **\[Costs]** tab.

In **Task cost**, you see the **Amount paid** and, in **Value source**, where it came from. Below are the extra costs logged and the status of each one.

![1.00](https://storage.googleapis.com/knowledge-hub-8987c.firebasestorage.app/images/79b498adceb4b6cf.webp)

To change the amount for this task only, click the pencil next to **Task cost**, change the amount and save. The amount becomes a **Manual adjustment** and stops following the cost table. To undo it, click **\[Back to the table value]**.

> \[!INFO]
> **Important:** the field team does not see the amount paid for the work. They see only the extra costs they logged.

### **Step 2. Log an extra cost**

The field team logs extra costs on their phones, and you can also log them in the task:

1. In the task's **\[Costs]** tab, click **\[Add extra cost]**.
2. Fill out **\[Item or service]**, **\[Category]** and **\[Amount (R\$)]**.
3. In **\[Cost borne by]**, choose who pays.
4. Click **\[Attach receipt]**.
5. Upload the invoice or receipt.
6. Click **\[Save cost]**.

The extra cost is **Awaiting approval**, and the task card on the Board shows how many costs are awaiting approval.

Some extra cost rules:

* the receipt is required and can be a PDF, JPG or PNG of up to 10 MB;

* amounts above R\$ 5,000.00 must be recorded as a maintenance ticket;

* if there is already an entry with the same item and the same amount in the task, the system warns you before saving.

### **Step 3. Approve costs in the Costs hub**

In the Task Manager, click the **\[Costs]** tab. At the top, the indicators show what is **Awaiting approval**, the **Approved**, the **Rejected** and the **Total in the period**.

Costs are grouped by listing. To find a cost, use the **\[Accommodation]**, **\[Status]**, **\[Cost borne by]**, **\[Period]** and **\[Category]** filters. The period uses the date the task was completed, so a task's cost only appears here after the task is completed.

![1.00](https://storage.googleapis.com/knowledge-hub-8987c.firebasestorage.app/images/5144b98f58ace903.webp)

To decide on a cost, use the buttons on its row:

* **\[Approve]**: approves the cost, and the **\[Undo]** button appears right after, in case you clicked by mistake;

* pencil (**Adjust**): changes the amount, who pays or the category before approving;

* **\[Reject]**: rejects the cost, with a reason of at least 10 characters that whoever logged it sees in the task.

#### **Approve several costs at once**

1. Select the listing to select all its pending costs, or select item by item.
2. Click **\[Approve selected]**.
3. Check the summary of the selected costs.
4. Click **\[Approve]**.

If another manager has already decided on a cost in the selection, it does not change, and the system shows how many were approved. To reject several costs at once, select the costs and click **\[Reject]** instead of **\[Approve selected]**.

#### **Adjust a cost before approving**

1. On the cost's row, click the pencil (**Adjust**).
2. Change the **\[Amount (R\$)]**, the **\[Cost borne by]** or the **\[Category]**.
3. Write the **\[Reason for the adjustment]**, with at least 10 characters.
4. Click **\[Save and approve]** or **\[Save without approving]**.

The original amount is kept in the history, and whoever logged the cost sees the adjustment and the reason in the task.

> \[!INFO]
> **Important:** when whoever logged the cost chose **\[I don’t know]** in **\[Cost borne by]**, use the pencil (**Adjust**) to set who pays before approving. If the task's reservation was canceled, the system warns that charging the guest may not be possible.

### **Step 4. Export the approved costs**

1. Choose the **\[Period]** and the other filters you want to export.
2. Click **\[Export spreadsheet]**.

Done! The spreadsheet is downloaded with the costs approved in the period, so you can pay your team and post them in your finances.

> \[!INFO]
> **Important:** the spreadsheet includes only approved costs. In this version, costs do not go automatically to Stays Finance: export the spreadsheet and post the amounts in Finance.

### **Step 5. Generate an owner's cost PDF**

At the end of the month, generate a PDF with an owner's costs to report to them.

1. In the Costs hub, choose the **\[Period]** and the other filters you want.
2. Click **\[Export PDF]**.
3. In **\[Owner]**, choose the owner.
4. Check the preview.
5. Click **\[Download PDF]**.

![1.00](https://storage.googleapis.com/knowledge-hub-8987c.firebasestorage.app/images/8f1acc060e8a189e.webp)

Done! The PDF includes the approved costs of the owner's listings, grouped by listing, with the date, type or item, team, who bears the cost and amount. At the end, it shows the **Total costs**, the amount **Charged to the owner** and the receipts for the costs charged to them.

> \[!INFO]
> **Important:** the PDF follows the Costs hub filters, shown in the preview under **Active filters**. Only owners with costs in the filter appear. Costs from listings without an active owner are left out, and the system tells you how many there are.
