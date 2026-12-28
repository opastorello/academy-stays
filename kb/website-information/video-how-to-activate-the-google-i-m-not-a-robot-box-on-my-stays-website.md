---
title: "How to turn on the Google \"I'm not a robot\" box on your Stays website"
document_id: "36000333899_en_us"
slug: "-video-how-to-activate-the-google-i-m-not-a-robot-box-on-my-stays-website-"
lang: "en-US"
portal: "academy"
category: "website-information"
category_id: "36000006125"
category_name: "Informações Sobre Site"
subcategory: "Google reCaptcha"
subcategory_id: "7868ae2af59e22ba"
source: "https://academy.stays.net/en/support/solutions/articles/36000333899--video-how-to-activate-the-google-i-m-not-a-robot-box-on-my-stays-website-"
updated: "2026-12-04"
created: "2026-01-15"
content_hash: "703058c04c703d4ce300dd591c94d08fff44bafe995b6882850f8362e195260e"
---

# How to turn on the Google "I'm not a robot" box on your Stays website

With Google reCAPTCHA, your Stays website shows the "I'm not a robot" box when guests pay for a booking. This protects your website from spam and automated payment attempts.

To turn on this feature, generate the keys in your Google account and enter them in the Stays App Center.

### **Step 1. Generate the keys in Google**

1. Go to the **[Google reCAPTCHA console](https://www.google.com/recaptcha/admin)** with your Google account.
2. Register your website and choose the type that shows the "I'm not a robot" box.
3. Enter your Stays website domain.
4. Copy the two keys Google generates: the **site key** and the **secret key**.

### **Step 2. Turn on the app in Stays**

1. Go to **\[App Center > Payment and Security > Google reCAPTCHA]**.
2. Under **App info**, click **\[Active]**.
3. Under **App Settings**, in the **API Key** field, paste the site key in **Public** and the secret key in **Private**.
4. Under **Apply Google reCAPTCHA in the website's payment routine?**, click **\[Active]**. This way, guests need to check the "I'm not a robot" box after entering their card details.
5. Click the green button with the floppy disk icon to save.

![1.00](https://storage.googleapis.com/knowledge-hub-8987c.firebasestorage.app/images/fb4d0093d305fb24.webp)

> \[!INFO]
> **Important:** fill in both keys. Without them, the app is incomplete and payments on your website may be affected.
