---
title: "How to issue NFS-e with the NFS-e app in Stays?"
document_id: "stays_doc_1795804640955"
slug: "how-to-issue-nfs-e-with-the-nfs-e-app-in-stays"
lang: "en-US"
portal: "academy"
category: "finance-tools"
category_id: "36000006714"
category_name: ""
subcategory: "Declarações fiscais"
subcategory_id: "36000318781"
source: ""
updated: "2026-12-14"
created: "2026-11-27"
content_hash: "047e08fb9b651ef3a63c86923e1f404882382257304b26344fb7a3f40b844ed4"
---

# How to issue NFS-e with the NFS-e app in Stays?

With the NFS-e app, you issue, check and cancel Brazilian service invoices (NFS-e) without leaving Stays. The app is built for vacation rental property managers who issue invoices to owners and guests: the owner's invoice comes filled in from the owner's statement, with taker, amount and description ready to review.

> \[!INFO]
> **Important:** the NFS-e app is in a pilot, available only to invited accounts. If your account does not have the app yet, talk to your account manager.

### **What do you need before you start?**

Gather this information with your accountant before the first invoice:

* the company's A1 digital certificate, as a .pfx or .p12 file of up to 5 MB, and its password;

* the company's Tax ID (CNPJ), legal name, municipal registration and tax regime;

* the IBGE code of the company's municipality (7 digits, for example 3550308 for São Paulo);

* the national tax code of each operation type the company issues: lodging, seasonal rental, property administration and intermediation;

* whether the ISS is withheld by the taker;

* the company's tax email and phone number, with area code.

> \[!INFO]
> **Important:** most municipalities receive the invoice through the national issuer (Emissor Nacional). Some still use the city hall's own system and require an accreditation before the first invoice. The app warns you on the company registration when this is your case and shows what to ask the city hall.

### **Who can use each function?**

Any user with access to the app can check invoices and companies. Actions depend on permissions the account administrator grants in **\[Roles]**:

* **Issue invoices**: issues NFS-e and reads owners and statements;

* **Cancel invoices**: sends the cancellation of an authorized invoice;

* **Manage companies and certificate**: registers and edits issuing companies and uploads the A1 certificate;

* **Manage external API token**: creates and revokes the tokens other systems use.

### **Step 1. Register the issuing company**

1. Go to the **\[Finance > NFS-e]** menu.
2. Click the **\[Companies]** tab.
3. Click **\[New company]**.

![1.00](https://storage.googleapis.com/knowledge-hub-8987c.firebasestorage.app/images/81fbc3fe3744d015.webp)

4. Fill out the **Identification** section with the Tax ID (CNPJ), legal name and trade name.
5. Fill out the **Registration and municipality** section with the municipal registration, the municipality's IBGE code and the state.
6. Fill out the **Service and numbering** section with the DPS series and the next DPS number.
7. Fill out the **Taxes** section with the tax regime and check **\[ISS withheld by the taker]** if it applies to the company.
8. Fill out the **Code per operation type** section with the national code of each operation the company issues.

![1.00](https://storage.googleapis.com/knowledge-hub-8987c.firebasestorage.app/images/f232074e70ea287e.webp)

9. Fill out the **Contact** section with the tax email and the phone number with area code.
10. Click **\[Save]**.

> \[!INFO]
> **Important:** each operation type needs its own national code. If an operation's code is missing, invoices of that type are not issued. Define the codes with your accountant.

Done! The company shows up in the list of issuing companies.

### **Step 2. Upload the A1 digital certificate**

1. On the **\[Companies]** tab, click the company you registered.
2. In the **A1 digital certificate** section, drag the .pfx or .p12 file or click to choose it.
3. Fill out the **\[Certificate password]** field.
4. Click **\[Test certificate]**.

![1.00](https://storage.googleapis.com/knowledge-hub-8987c.firebasestorage.app/images/4f45c7ef74ee03fc.webp)

5. Click **\[Save]**.

> \[!INFO]
> **Important:** the file and the password are encrypted and never come back to the screen. To change only the password, type the new one: it is tested against the stored certificate.

Done! The **Certificate** column in the list shows how long the certificate is valid.

### **Step 3. Complete the city hall accreditation, if the app asks for it**

This step only applies to companies in municipalities that issue through the city hall's system. In this case, the company registration shows the **City hall** section with the **Before the first note** notice and the steps for each system.

1. Follow the steps in the **City hall** section with your municipality's city hall.
2. Fill out the fields the section asks for, such as the RPS range, the ISS rate or the web service user and password.
3. Check **\[Accreditation at the city hall done]**.
4. Click **\[Save]**.

> \[!WARNING]
> **Attention:** check **\[Accreditation at the city hall done]** only after completing the steps with the city hall. Without the accreditation, the city hall rejects the invoice.

Done! The company can now issue through the city hall's system.

### **Step 4. Issue an invoice to an owner**

1. Click the **\[Issue]** tab.
2. In the **Provider and environment** section, select the company in the **\[Issuing company]** field.
3. Select the **\[Environment]**: **Homologation, no fiscal value** to test or **Production** to issue a valid invoice.
4. In the **Owner (optional)** section, search for the owner by name or Tax ID (CPF or CNPJ).
5. Select the statement **\[Month]**.

![1.00](https://storage.googleapis.com/knowledge-hub-8987c.firebasestorage.app/images/0ed6c42419eb874f.webp)

6. Check the lines paid in the month and select the ones that go into the invoice.
7. Review the **Service taker** and **Taker's address** sections, which come filled in from the owner's registration.
8. In the **Service and amounts** section, select the **\[Operation type]**.
9. Review the amount, the description and the competence date.
10. Check the **Emission preview**.

![1.00](https://storage.googleapis.com/knowledge-hub-8987c.firebasestorage.app/images/b412375aa1e034fd.webp)

11. Click **\[Issue NFS-e]**.

> \[!WARNING]
> **Attention:** in **Production**, the invoice has fiscal value and can only be undone by cancellation. Review the data before issuing.

Done! The screen shows the NFS-e number and the documents to download.

### **Step 5. Issue a standalone invoice**

Use a standalone invoice for an invoice that does not come from an owner's statement, such as a guest's invoice.

1. Click the **\[Issue]** tab.
2. Select the **\[Issuing company]** and the **\[Environment]**.
3. Leave the **Owner (optional)** section blank.
4. Fill out the **Service taker** section with the name or legal name and the Tax ID (CPF or CNPJ) of who receives the invoice.
5. Fill out the **Taker's address** section, if needed.
6. Fill out the **Service and amounts** section with the operation type, description, amount and competence date.
7. Click **\[Issue NFS-e]**.

> \[!INFO]
> **Important:** the taker's address is required when the company withholds the ISS. Otherwise it is optional, but once you fill out one field, the others become required, except the complement.

Done! The invoice shows up on the **\[Invoices]** tab.

### **Step 6. Check invoices and download the documents**

1. Click the **\[Invoices]** tab.
2. Search for the invoice by number, taker, access key or Tax ID (CNPJ).
3. Filter by status, if needed: **Authorized**, **Processing**, **Rejected** or **Cancelled**.

![1.00](https://storage.googleapis.com/knowledge-hub-8987c.firebasestorage.app/images/4a77528df57da858.webp)

4. Click **\[XML]** to download the authorized XML or **\[PDF]** to download the DANFSe.

Done! The file is downloaded to your computer.

### **Step 7. Cancel an invoice**

1. On the **\[Invoices]** tab, find the authorized invoice.
2. Click **\[Cancel]**.
3. Select the **\[Reason]**: **Emission error**, **Service not provided** or **Other**.
4. Fill out the **\[Description]** with the reason for the cancellation, with at least 15 characters.

![1.00](https://storage.googleapis.com/knowledge-hub-8987c.firebasestorage.app/images/aeb849aca3d4a550.webp)

5. Click **\[Confirm cancellation]**.

> \[!WARNING]
> **Attention:** the cancellation cannot be undone. In some municipalities, the city hall only receives a review request: the invoice stays authorized until it decides.

Done! The invoice moves to the **Cancelled** status, and the **\[Event]** button downloads the cancellation receipt.

### **Step 8. Integrate another system through the API**

Use this step if your company issues invoices from another system, such as an ERP.

1. Click the **\[Integration]** tab.
2. Click **\[Create token]**.
3. Fill out the **\[Token name]** with the name of the system that will use the token, for example Finance ERP.
4. Click **\[Create token]** to confirm.
5. Click **\[Copy]** to copy the token.

![1.00](https://storage.googleapis.com/knowledge-hub-8987c.firebasestorage.app/images/8375d432566b9758.webp)

> \[!WARNING]
> **Attention:** the token is shown only once. If you lose the token, revoke the old one and create another.

6. Click **\[Download OpenAPI specification]** and send the file to the team doing the integration.

Done! The other system can now issue and download this account's invoices. To turn off access, click **\[Revoke]** next to the token.

### **Frequently asked questions**

#### **Can I test before issuing a valid invoice?**

Yes. When issuing, select the **Homologation, no fiscal value** environment. The invoice goes through the same validations but has no fiscal value.

#### **Why can't a statement line be selected?**

The app shows apart, with the reason, the lines that cannot go into the invoice:

* the reservation credit, which is the owner's income and not a service provided to them;

* lines already in an authorized NFS-e;

* lines in another currency.

When an invoice is cancelled or rejected, its lines become free again.

#### **What does an invoice in processing mean?**

The city hall received the invoice and has not answered yet. The app checks again when you open the **\[Invoices]** tab. The documents become available as soon as the city hall answers.

#### **What do I do when the invoice is rejected?**

Read the reason shown on the invoice: it comes from the city hall or from the Sefin Nacional and says which data to fix. Fix the data on the company registration or on the issue screen and issue again. The posts of a rejected invoice become free again.

#### **What happens when the certificate expires?**

The company list shows **Certificate expired**, and issuing stops. Upload the new certificate on the company registration, as in Step 2.

#### **Does the app calculate IBS and CBS?**

The app sends the IBS and CBS classification of each operation. The amounts are calculated by the Sefin Nacional and come back in the authorized invoice. On the company registration, the **IBS and CBS** section shows the rates in force.

:::internal

### **For support: how to diagnose an issuing problem**

Start with what the client sees on the screen. The app's error message already says who rejected it (the app, the Sefin Nacional or the city hall) and, almost always, the missing data.

1. Ask the client for the invoice number or access key, the issuing company's name and the message that appeared.
2. On the **\[Invoices]** tab, check the invoice status and the rejection reason, if any.
3. On the **\[Companies]** tab, open the company and check the certificate, the codes per operation type and, in municipalities with their own system, the **City hall** section.
4. Click **\[Test certificate]** to rule out a wrong password or an expired certificate.

#### **Common errors and what to advise**

* **Register a company first**: the account has no issuing company yet. Advise Step 1;

* **This company has no A1 certificate** or **Could not open the certificate: check the file and the password**: advise Step 2 with the right .pfx or .p12 file and its password;

* **Certificate expired**: the client needs to renew the certificate with the certificate authority and upload it again;

* **Missing or invalid data**: the message names the field. The most common cases are a blank national code for the operation and a missing taker's address for a company that withholds the ISS;

* **City not found among the IBGE municipalities**: the city in the taker's address is spelled differently from IBGE or has the wrong state;

* **Owner not found, or without active listings**: the app only finds owners with an active main listing. Check the owner's registration in Stays;

* **The owner's registration has no CPF or CNPJ**: the client needs to complete the owner's registration before issuing;

* **The Sefin Nacional rejected the DPS** or **The city hall system rejected the DPS**: read the code and the text after the colon. They say which data the city hall did not accept. A phone number without area code and a wrong service code are the most common causes;

* **Confirm on the company that the accreditation at the city hall is done before issuing**: the client has not checked the accreditation yet. Advise Step 3;

* rejection with codes 1433, L018 or E138: the city hall has not enabled web service issuing for the Tax ID yet. The client needs to complete the accreditation with the city hall;

* rejection with code 334: the city hall does not accept the DPS series. The client confirms the series with the city hall and fixes the registration;

* **The RPS range released by the city hall is used up** or rejection with codes E004 or E090: the client requests a new range on the city hall portal and updates the company;

* **The city hall is still processing this NFS-e**: this is not an error. Ask the client to wait a few minutes and open the **\[Invoices]** tab again;

* **You do not have permission for this action**: the account administrator needs to grant the right permission in **\[Roles]**;

* **The municipality does not accept the DPS at the Sefin Nacional for the company tax regime, and the app does not issue through its city hall system yet**: the app does not serve this municipality yet.

#### **When to escalate**

Escalate to the Finance product team in these cases:

* **Unexpected server error** that repeats after a new attempt;

* **Could not reach the Sefin Nacional** or the city hall system for more than 1 hour;

* **Stays has not enabled** a route for this app;

* municipality not served by the app;

* invoice in processing for more than 24 hours;

* rejection by the city hall or the Sefin Nacional with data that looks right.

When escalating, include the account, the issuing company (Tax ID), the invoice number or access key, the time of the attempt and the full text of the message.
:::
