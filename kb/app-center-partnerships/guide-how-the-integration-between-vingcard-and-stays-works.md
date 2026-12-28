---
title: "Guide: how the integration between Vingcard and Stays works"
document_id: "stays_doc_1795793749029"
slug: "guide-how-the-integration-between-vingcard-and-stays-works"
lang: "en-US"
portal: "academy"
category: "app-center-partnerships"
category_id: "36000193061"
category_name: ""
subcategory: ""
subcategory_id: ""
source: ""
updated: "2026-11-27"
created: "2026-11-27"
content_hash: "78e13b2fc02391f352be27eaf0462e3e4629d928d27889c9ac4053672eb5db94"
---

# Guide: how the integration between Vingcard and Stays works

With the integration between Vingcard and Stays, each reservation automatically creates a passcode for the property's lock. The passcode is valid only during the stay and shows in the Stays reservation.

Vingcard is the locks and access control brand of the ASSA ABLOY group. The integration works through Livvi, Vingcard's cloud platform, which brings together locks, an app and a management dashboard.

### **What the integration does**

* **A passcode for each reservation:** each Stays reservation creates, in Livvi, a passcode (PIN) and a mobile key for the guest.

* **Valid for the stay:** the passcode is valid from the reservation's check-in time to its check-out time. If the reservation date or time changes, Livvi updates the passcode.

* **Passcode in the Stays reservation:** the passcode shows in the reservation, in the **\[DOOR\_PASSCODE]** custom field.

* **Facial enrollment:** in buildings with facial recognition in common areas, the **\[FACE\_RECOGNITION\_ENROLLMENT]** field receives the link for the guest to enroll.

* **Remote management:** in the Livvi app and dashboard, you can change passcodes, open the door remotely, see the access history and get low-battery alerts.

> \[!INFO]
> **Important:** facial recognition, QR code, building entrance access and passcodes depend on the installed equipment. Check with Vingcard what's available in your installation.

### **What you need before you start**

* An active Livvi plan with the reservations module.

* Vingcard locks or locks from a brand integrated with Livvi. If you don't have locks yet, you can buy them from Vingcard.

* Organization owner access in Livvi. Only the person who signed the contract with Vingcard can set up the integration.

The integration is available in all Stays plans and doesn't add any charge to your Stays invoice.

### **Step 1. Turn on the app in Stays**

1. Go to **\[App Center > Listings Management]** and click **\[Livvi by Vingcard]**.
2. Under **\[App info]**, click **\[Active]**.
3. Under **\[App Settings]**, select **\[Yes]** for **\[Search for cloned groups as individual listings?]** and **\[Search for price groups as individual items?]**. This way, each unit can be linked to its door.
4. In the **\[API Keys]** section, click **\[Add Account]**. Stays creates the login and password for the integration, shown under **\[Authorization]**.

Keep this screen open. You'll come back to it in Step 3.

### **Step 2. Set up the integration in Livvi**

The organization owner must do this step in Livvi.

1. Go to **\[Integrations]** > **\[Stays]**.
2. In the **\[Stays Credentials]** section, enter the login and password created in Stays. In Livvi, these fields are called **\[Client ID]** and **\[Client Key]**.
3. In the **\[Notification URL]** section, click **\[Copy URL]**.

### **Step 3. Paste the Livvi address in Stays**

On the Livvi by Vingcard app screen in Stays, paste the address you copied from Livvi in the **\[Notifications link]** field.

### **Step 4. Link each door to its listing in Livvi**

1. In Livvi, go to **\[Integration Listings]**.
2. Link each door (**Livvi Device**) to the matching listing (**Stays Listing**).
3. Click **\[Save integration mapping]**.

> \[!WARNING]
> **Attention:** check that each door is linked to the right listing. If a door is linked to the wrong listing, the guest gets the passcode for another property.

Done! From now on, each new reservation creates a passcode in Livvi, and the passcode shows in the Stays reservation.

### **How the guest gets the passcode**

Livvi sends the passcode to the guest by SMS and email. This is turned on by default.

You can also send the passcode with Stays automated messages by adding the **\[DOOR\_PASSCODE]** field to the message text.

> \[!INFO]
> **Important:** if you send the passcode through both Stays and Livvi, the guest gets two messages. Choose one channel. To turn off Livvi messages, go to **\[Settings > Location Settings > System Messages]** in Livvi.

### **If the passcode doesn't show in the reservation**

Check these points:

* The Livvi by Vingcard app is **\[Active]** in the Stays App Center.

* The door is linked to the right listing in **\[Integration Listings]**, in Livvi.

* Your Livvi plan includes the reservations module.

* The address in the Stays **\[Notifications link]** field is the same one shown in Livvi.

If the Livvi address goes offline, Stays turns off sending after 3 failed attempts. To turn it back on, save the **\[Notifications link]** again.

### **Vingcard plans and support**

Vingcard charges a monthly subscription per door, with Basic, Pro and Enterprise plans. These are Vingcard plans, not Stays plans. To learn about the plans, fill out the **[Vingcard interest form](https://buildtorent.vingcard.com/latin-america/pt/livvi#gw-group-form-6cf9a7d066)**.

For questions about locks, batteries, Bluetooth, access card or biometric enrollment, changing the door owner or resetting, contact Vingcard support at **<suporte.br@vingcard.com>**. Include the door ID, which is on the door details screen in Livvi.
