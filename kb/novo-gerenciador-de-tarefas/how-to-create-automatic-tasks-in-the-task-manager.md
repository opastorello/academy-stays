---
title: "How to create automatic tasks in the Task Manager"
document_id: "stays_doc_1795461496289"
slug: "how-to-create-automatic-tasks-in-the-task-manager"
lang: "en-US"
portal: "academy"
category: "novo-gerenciador-de-tarefas"
category_id: "stays_cat_1795006284171"
category_name: "Novo Gerenciador de Tarefas"
subcategory: "Guia de uso da ferramenta"
subcategory_id: "stays_cat_1795006430910"
source: ""
updated: "2026-12-08"
created: "2026-11-23"
content_hash: "15a089c67d5eb584750ce4d5ea006106a1b993593a22dec32ebc30485acf6237"
---

# How to create automatic tasks in the Task Manager

An automation creates tasks on its own, based on reservations or on fixed calendar dates. This way, cleanings, inspections and maintenance enter your team's workflow without being created one by one, and they adjust when the reservation changes.

### **Step 1. Create the automation**

1. In the Task Manager, click **\[Automations]** in the upper right corner.
2. Click **\[Create task automation]**.
3. In **Task type**, choose **\[Inspection]**, **\[Cleaning]**, **\[Maintenance]** or **\[Other]**.
4. In **Main definitions**, fill out the **\[Task title]**.
5. If you want, write the **\[Task description (optional)]** and use the **\[PT]**, **\[EN]** and **\[ES]** tabs to add the text in the other languages.
6. In **Listings**, choose where the automation applies: keep **\[Automate task for all listings]** turned on, or turn it off and choose the units, buildings or groups in **\[Select accommodations]**.

![1.00](https://storage.googleapis.com/knowledge-hub-8987c.firebasestorage.app/images/8756b55527ccfba0.webp)

### **Step 2. Define the assignee and the scope**

1. In **Responsibility (optional)**, turn on **\[Set task responsible]** so the tasks are created with a name already assigned.
2. In **Task scope**, turn on **\[Define mandatory checklist for task completion]** and write the steps of the service.
3. If your operation requires a photo to close the task, turn on **\[Photo submission is required for task completion]**.

The checklist appears in every task the automation creates. You can turn on the checklist and the photo together.

### **Step 3. Choose when the task must be done**

In **Scheduling**, answer **\[When does this task need to be done?]**:

* **\[Before check-in]**, **\[After check-in]**, **\[Before checkout]** or **\[After checkout]**: the task is created from each reservation;

* **\[On a recurring schedule]**: the task is created on fixed dates, regardless of reservations.

Still in **Scheduling**, fill out **\[What is the estimated time to complete this task? (optional)]** in hours and minutes. The estimate helps you manage your team's time and is the basis for the actual duration. **[Learn more.](/en-US/support/solutions/articles/stays_doc_1795461568141)**

![1.00](https://storage.googleapis.com/knowledge-hub-8987c.firebasestorage.app/images/5d6c9318c455a34d.webp)

#### **Set up a recurring automation**

Use recurrence for services that do not depend on reservations, such as weekly pool maintenance or a monthly inspection.

1. In **\[When does this task need to be done?]**, choose **\[On a recurring schedule]**.
2. In **\[How often should this task be done?]**, choose the interval and the unit in **\[every]**: **\[days]**, **\[weeks]**, **\[months]** or **\[years]**.
3. For weekly recurrence, choose the days in **\[Repeat on]**.
4. For monthly recurrence, choose the **\[Day:]** of the month or the **\[Week:]**, such as the first or the last.
5. Choose the date in **\[Select the start date]**.
6. If the task can be done with a guest in the listing, turn on **\[This task can be done with guests in the accommodation]**.
7. Enter the estimated time for the task.

![1.00](https://storage.googleapis.com/knowledge-hub-8987c.firebasestorage.app/images/02c03c1ebaed20d7.webp)

> \[!INFO]
> **Important:** in a recurring automation, the estimated time is required, from 15 minutes to 8 hours. If a reservation falls on the time of a recurring task, the task is rescheduled automatically.

### **Step 4. Apply it to reservations already confirmed**

In **Retroactive Task Update**, turn on **\[Enable retroactive update]** if the automation should also apply to reservations already confirmed. Stays looks for the reservations confirmed in the last 12 months and creates the tasks for the ones that have not happened yet.

1. Turn on **\[Enable retroactive update]**, if you want.
2. Click **\[Save]**.

Done! The automation is active and starts creating tasks on its own.

![1.00](https://storage.googleapis.com/knowledge-hub-8987c.firebasestorage.app/images/fe441407f3bd5e0a.webp)

### **Where does the created task appear?**

The automation creates the task when there is a reservation with the configured check-in or checkout, within 1 minute of the change to the reservation. Without a reservation, the automation stays only on the automations screen.

* with an assignee defined: the task is created in the **\[To Do]** column, already with the person's name;

* without an assignee: the task is created in the **\[Automation tasks]** column and needs to be assigned by the team.

If there is no next reservation after the checkout, the task has no deadline and does not appear as overdue. When the next reservation comes in, the same task gets the deadline.

### **What happens when the reservation changes?**

The task follows the reservation:

* **date changed**: the task's deadline and priority adjust automatically;

* **reservation canceled**: the task stays on the Board with the **Canceled** badge, and you decide whether to complete or close it;

* **reservation reactivated**: the task goes back to normal;

* **reservation deleted**: the task is closed automatically.

All these changes are recorded in the task's **\[Logs]**.

### **Why is there only one task between two reservations?**

When you have two automations for the same task type on the same listing, one **\[After checkout]** and another **\[Before check-in]**, the system creates a single task for the gap between the reservations. It starts at one guest's checkout and is due at the next guest's check-in. This way, your team does not do two cleanings for the same gap.

* if the two automations have different deadlines, the earlier deadline applies;

* if a reservation comes in during the gap, the task applies to the new reservation and the system creates another task for the following gap;

* different task types, such as Cleaning and Inspection, still create one task each.

### **How do you manage automations?**

On the **\[Automations]** screen, you see all automations and how many are active. To find an automation, use the **\[Title]**, **\[Type]**, **\[Status]**, **\[Trigger]**, **\[Responsible]** and **\[Accommodations]** filters. You can view them as **\[Cards]** or as a **\[List]**.

Use the toggle in the corner of each automation to turn it on or off. A turned-off automation stops creating new tasks. In the three-dot menu, you can **\[Duplicate]** or **\[Delete]** it.

> \[!INFO]
> **Important:** you cannot edit an automation after it is created yet. To change a setting, delete the automation and create a new one.

> \[!INFO]
> **Important:** changing the assignee of a task created by an automation applies only to that task. The automation settings stay the same for the next tasks. **[Learn more.](/en-US/support/solutions/articles/stays_doc_1795461518936)**
