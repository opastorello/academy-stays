---
title: "How to monitor operations in the Task Manager"
document_id: "stays_doc_1795461568141"
slug: "how-to-monitor-operations-in-the-task-manager"
lang: "en-US"
portal: "academy"
category: "novo-gerenciador-de-tarefas"
category_id: "stays_cat_1795006284171"
category_name: "Novo Gerenciador de Tarefas"
subcategory: "Guia de uso da ferramenta"
subcategory_id: "stays_cat_1795006430910"
source: ""
updated: "2026-12-01"
created: "2026-11-23"
content_hash: "3dc36e18485e8ca9a81cebc69f4025d7848e12b61b122b44419ce439887520ac"
---

# How to monitor operations in the Task Manager

The Task Manager shows how your operation is doing without you having to open task after task. On one screen, you see which listings are ready for the next guest. In each task, you see how long the service really took.

> \[!INFO]
> **Important:** the screens in this article are for whoever manages the operation. The field team still sees only their own tasks. **[Learn more.](/en-US/support/solutions/articles/stays_doc_1795461471004)**

### **How do you know if each listing is ready?**

In the Task Manager, click the **\[Cleaning status]** tab. The screen lists all listings, dirty ones first, sorted by the next arrival.

At the top, four indicators summarize the operation:

* **Dirty**: waiting for cleaning, with how many have an arrival today;

* **Clean**: ready to receive guests;

* **Staying**: with a guest staying, they count as dirty;

* **No badge**: listings that have never been occupied.

In each row, you see the listing's **Status**, the **Situation**, the **Last checkout** and the **Next check-in**. To find a listing, use the **\[Accommodation]**, **\[Status]** and **\[Cleaning trigger]** filters.

![1.00](https://storage.googleapis.com/knowledge-hub-8987c.firebasestorage.app/images/ee0999c470a31b8f.webp)

#### **How is the badge calculated?**

The listing becomes **Clean** when a Task Manager cleaning task is completed after the last guest's checkout. While a guest is staying, it stays **Dirty**.

The **Situation** column explains the reason for the badge, for example:

* **Awaiting cleaning**: the guest checked out and the cleaning is not completed yet;

* **Cleaning in progress**: the task has started and the badge changes to **Clean** when it is completed;

* **Cleaned before checkout**: the cleaning was completed before the guest checked out, so it does not count;

* **No valid cleaning**: the completed cleaning belongs to another reservation.

> \[!INFO]
> **Important:** you cannot mark a listing as clean manually. The badge changes only when the cleaning task is completed.

#### **See the details of a listing**

1. On the listing's row, click **\[Open]**.
2. Check the reason for the badge in **Status now**.
3. Check the last checkout, the current stay and the next arrival in **Reservations**.
4. In **Window cleanings**, click **\[View task]** to open the cleaning.

![1.00](https://storage.googleapis.com/knowledge-hub-8987c.firebasestorage.app/images/75e5f5fcf02bd51d.webp)

If the **Some listings' reservations could not be read** notice appears, their status may be out of date. Try again in a few minutes.

### **How do you know how long a task took?**

Open the task on the **\[Board]**. In the **\[Task]** tab, under **Overview**, you see the **Estimated duration** and the **Actual duration**. **[Learn more.](/en-US/support/solutions/articles/stays_doc_1795461518936)**

The actual duration is the time between the first time the task moved to **In Progress** and the moment it was completed. Next to it, the system shows whether it was **within plan** or **over plan**. Up to 10% over the estimated duration still counts as within plan.

![1.00](https://storage.googleapis.com/knowledge-hub-8987c.firebasestorage.app/images/0282ef8debb86388.webp)

The task shows **No actual duration** when it:

* was completed without going through **In Progress**;

* has no estimated duration;

* was closed without being performed;

* was closed because the reservation was deleted.

When the actual duration is more than 3 times the estimate, it appears as **outside the metric** and is not included in the performance indicators. This usually happens when someone forgets to complete the task at the end of the service.

> \[!INFO]
> **Important:** to measure time, your team needs to start the task when the service begins. In the field app, this is the **\[Start now]** button. **[Learn more.](/en-US/support/solutions/articles/stays_doc_1795461543919)**

The estimated duration comes from the **\[How long should this task take to be completed?]** field, in the task or in the automation that created it. **[Learn more.](/en-US/support/solutions/articles/stays_doc_1795461496289)**

### **How do you track performance on the Dashboard?**

In the Task Manager, click the **\[Dashboard]** tab. At the top, a sentence summarizes the period: how many tasks your team completed, how many on time and what is overdue right now.

Use the filters to choose what to view:

* **\[Range]**: the last few days or a custom date range;

* **\[Comparison period]**: the previous period, to see whether the numbers went up or down;

* **\[Accommodation]**: all or only some;

* **\[Task type]**: all or only some.

![1.00](https://storage.googleapis.com/knowledge-hub-8987c.firebasestorage.app/images/13a9721f2cbcd393.webp)

The Dashboard has four sections. The cards in **Needs your attention** take you straight to where the problem is solved.

#### **Needs your attention**

* **Overdue tasks**: passed the deadline without being completed;

* **At risk of delay**: due by the end of tomorrow and not completed yet;

* **Urgent tickets**: high-priority tickets that have not reached Service completed yet;

* **Costs to approve**: extra costs logged by your team that are waiting for your decision.

#### **Delivery and deadline**

* **Completed tasks** and **High priority**: how many tasks were completed and how many were high priority;

* **On-time completion**: how many were completed by the deadline;

* **Actual ÷ planned time**: the sum of the actual durations divided by the sum of the estimated durations;

* **Deadline status**: the period's tasks split into on time, late, overdue and at risk;

* **On-time completion, month by month**: the trend over the last 12 months.

#### **Team**

The table shows each team member with completed tasks, the on-time percentage, actual ÷ planned time and the **Workload**. The workload is the open tasks due by Sunday of the week, including overdue ones. Click **\[By workload]** to see who has the most tasks.

#### **Maintenance and cost**

* **Maintenance backlog**: tickets that were not rejected and have not reached Service completed yet;

* **Cost per accommodation**: the cost of completed tickets divided by the listings;

* **By accommodation**: the list of listings, from the one that cost the most to the one that cost the least.

![1.00](https://storage.googleapis.com/knowledge-hub-8987c.firebasestorage.app/images/0358267a4573813e.webp)

#### **Hide a card**

1. On the card, click the three-dot menu.
2. Click **\[Hide card]**.

To see it again, click **\[Hidden cards]** and then **\[Show all]**.

#### **Export the data**

1. Choose the filters for the data you want to export.
2. Click **\[Export spreadsheet]**.

Done! The spreadsheet is downloaded with one tab for each section and one tab with the filters used.

> \[!INFO]
> **Important:** only whoever manages the operation can access the Dashboard. Anyone without this access sees the **You don't have access to the Dashboard** notice and keeps using the Task Board.
