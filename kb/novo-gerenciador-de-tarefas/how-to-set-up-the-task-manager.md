---
title: "How to set up the Task Manager"
document_id: "stays_doc_1795461471004"
slug: "how-to-set-up-the-task-manager"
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
content_hash: "c60b458da623f73daae645bad005a484a930ac72bc43baeb2455d7fb6c929491"
---

# How to set up the Task Manager

Before your team starts using the Task Manager, you define who manages and who performs the work, how much each service costs, which suppliers serve your operation and how notifications arrive. You do this setup once and can adjust it when your operation changes.

### **Step 1. Activate the Task Manager**

1. Go to **\[App Center > Task Manager]**.
2. Click **\[Activate]**.

After activation, the **\[Task Manager]** menu appears in the system.

### **Step 2. Define who manages and who performs the work**

The Task Manager has two profiles, defined by the permissions of each user's role:

* **manager**: uses the Task Manager on the computer and does what the role's permissions allow, such as assigning work, approving tickets and costs or changing the settings;

* **field**: uses the field app on the phone and sees only the tasks assigned to them.

The default Stays roles already come with the Task Manager permissions, so you do not need to create a role for the field team:

* **\[sysadmin]**, **\[Director]** and **\[SupervisorOperacional]** are managers, with all permissions;

* **\[staff]**, the team member role, is field, with **\[View App]** and **\[Execute own tasks]**;

* **\[agent]** has no access to the Task Manager.

To give access to someone on the field team:

1. Go to **\[Users and Guests > Users]** and open the user. If the person is not registered yet, register them first.
2. Click **\[Permissions]**.
3. In **Roles**, select **\[staff]**.
4. Save the permissions.

> \[!INFO]
> **Important:** custom roles are only available on the Agency plan. With a custom role, you choose a different combination of permissions for the field team.

To create a custom role:

1. Go to **\[Users and Guests > Roles & Permissions]**.
2. In **Custom roles**, type the role name and click **\[Create new role]**.
3. In the **Task Manager** group, select the permissions the role will have.
4. Assign the role to the user in **\[Permissions]**.

Anyone with any other Task Manager permission is a manager. The available permissions are:

* **\[View App]**: required to access the Task Manager;

* **\[View all tasks]**: includes tasks without an assignee;

* **\[Manage tasks]**: create, edit, assign, reschedule and delete tasks;

* **\[Execute own tasks]**: start and complete tasks, fill out the checklist, send photos and log costs on assigned tasks;

* **\[View dashboard]**: access the Dashboard;

* **\[Edit settings]**: change automations and settings;

* **\[View costs]**: see cost amounts.

The field team does not see other people's tasks, tasks without an assignee or the amount paid for the work. When they find a problem, they open a ticket instead of creating a task. **[Learn more.](/en-US/support/solutions/articles/stays_doc_1795461543919)**

> \[!INFO]
> **Important:** if you change someone's permissions while the Task Manager is open, that person sees the **Your access has changed** notice and needs to reload the page.

### **Step 3. Build the cost table**

The cost table defines how much your company pays for each task. The amount goes into each task as an approved cost.

1. In the Task Manager, click the gear icon in the upper right corner.
2. Click **\[Task costs]**.
3. In **Default cost per task type**, choose the **\[Mode]** for each type: **\[Fixed per task]** or **\[Per hour]**.
4. Fill out the **\[Amount (R\$)]**.
5. In **\[Cost borne by]**, choose who pays: **\[Manager]**, **\[Owner]**, **\[Guest]**, **\[Cleaning fee]** or **\[Insurance]**.
6. In **Listing adjustments**, fill out only the listings where the amount differs from the default.
7. Save the table.
8. Choose whether the change applies to **\[New tasks only]** or to **\[New and existing future tasks]**.

![1.00](https://storage.googleapis.com/knowledge-hub-8987c.firebasestorage.app/images/3d510631424902f6.webp)

In the listing adjustments, an empty cell uses the default amount. To apply the same amount to several listings, select the listings and click **\[Apply value]**.

> \[!INFO]
> **Important:** the task cost is what your company pays for the service to be done. It can use the amount of a listing fee, but it does not change the fee charged to the guest, which stays set up on the listing. The Maintenance cost applies only to your own team: with a supplier, the cost comes from the quote chosen in the ticket.

#### **Use a listing fee as the cost**

If you already charge a per-reservation fee on the listing, such as the cleaning fee, the task cost can come from it. This way, you do not need to type the amount for each listing.

1. On the task type row, in **Stays listing fee**, turn on **\[Use fee]**.
2. Choose the listing fee and click **\[Continue]**.
3. Check the summary: how many listings get the fee amount, how many typed amounts will be replaced and which listings are left to fill in.
4. Click **\[Use fee]**.
5. Click **\[Save]**.
6. Choose whether the change applies to **\[New tasks only]** or to **\[New and existing future tasks]**.

![1.00](https://storage.googleapis.com/knowledge-hub-8987c.firebasestorage.app/images/eb84d9edc26d6341.webp)

Each listing gets the fee amount set on its own listing, and the task type default becomes the fee's global value. When the fee changes on the listing, click the refresh icon next to **On** to bring in the new amounts.

> \[!INFO]
> **Important:** only fixed-value fees charged per reservation and in reais become a cost. If the listing does not have the fee or is in another currency, it is flagged with an alert and uses the default cost until someone fills in the amount.

Some listing fee rules:

* while the fee is on, the task type mode stays **Fixed per task**;

* when you turn on the fee, the amounts already typed in the listing adjustments are replaced;

* if you change a listing's amount, it stops following the fee and does not change when you update the Stays values. To go back to the listing amount, click the undo icon next to it;

* to choose another fee, click the swap icon next to the default amount;

* who pays is still what you chose in **\[Cost borne by]**.

Completed tasks and tasks with a manual adjustment never change when you edit the table. **[Learn more.](/en-US/support/solutions/articles/stays_doc_1795461619847)**

### **Step 4. Register the suppliers**

Suppliers are the outsourced companies and freelancers that perform tasks and tickets.

1. In **\[Settings]**, click **\[Suppliers]**.
2. Click **\[+ New supplier]**.
3. In **Identification**, choose the **\[Type]**, **\[Company]** or **\[Freelancer]**, and fill out the **\[Supplier name]**.
4. Fill out the **Contact**, the **Service types** and the **Listings served**.
5. If you want, fill out the **\[Payment method]** and the supplier's **Team members**.
6. Save the registration.

The supplier is now available for assigning tasks and tickets.

![1.00](https://storage.googleapis.com/knowledge-hub-8987c.firebasestorage.app/images/d80bc5d81c73bcf4.webp)

> \[!INFO]
> **Important:** your own team members, including day cleaners, stay in **\[Users]**. The people registered under a supplier do not get access to Stays or to the field app.

To stop using a supplier, click the deactivate icon on their row. The system asks you to move their future tasks to another assignee or to **Unassigned tasks**. The history still shows the supplier's name.

### **Step 5. Turn on the vacant listing cleaning**

When a listing stays many days without a guest, it needs a cleaning before the next arrival. The vacant listing rule creates this cleaning automatically.

1. In **\[Settings]**, click **\[Vacant listing]**.
2. Turn on **\[Create a cleaning when the listing stays empty past the limit]**.
3. In **\[Vacant days limit]**, enter how many days the listing can stay vacant without a cleaning.
4. If you want, turn on **\[Owner use and maintenance blocks interrupt the count]**.
5. Save the rule.

When the gap between the checkout and the next check-in exceeds the limit, the cleaning is scheduled 2 days before the check-in. In **Preview on the next arrivals**, you can see how the rule applies before you save.

![1.00](https://storage.googleapis.com/knowledge-hub-8987c.firebasestorage.app/images/5fc03a6ea62f273f.webp)

In **Listing adjustments**, set a different limit for each listing or turn off the rule where the owner handles the cleaning. A new listing, or one without a stay in the last 120 days, counts as vacant and gets a cleaning before the first guest. The cleaning is created in **Unassigned tasks**, linked to the arriving reservation, and is not created if there is already a cleaning in that gap.

### **Step 6. Enable notifications**

The Task Manager sends a push notification when a task is assigned to someone and when a task is completed. Each person enables notifications in their own profile:

1. Click your avatar in the upper right corner.
2. Click **\[Profile]**.
3. In the **Notifications** section, click **\[Enable notifications]**.
4. Allow notifications when the browser asks.

Done! The Task Manager is set up, and your team now receives notifications for assigned and completed tasks.

> \[!INFO]
> **Important:** if your company does not use Stays notifications yet, an administrator needs to enable them first in **\[App Center > Communication > Stays Notifications]**. **[Learn more.](/en-US/support/solutions/articles/stays_doc_1777565933929_en_us)**
