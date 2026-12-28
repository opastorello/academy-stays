---
title: "Listing photos wrong on Airbnb: missing, out of order or without a photo tour"
document_id: "stays_doc_1797538894817"
slug: "listing-photos-wrong-on-airbnb-missing-out-of-order-or-without-a-photo-tour"
lang: "en-US"
portal: "academy"
category: "channel-managers"
category_id: "36000006828"
category_name: "Channel Managers"
subcategory: ""
subcategory_id: ""
source: ""
updated: "2026-12-17"
created: "2026-12-17"
content_hash: "6de2b51de154c8d2ec832b78ff585bdacb04895ba9830988500da38cb0acef8c"
---

# Listing photos wrong on Airbnb: missing, out of order or without a photo tour

When your photos are right in Stays but look different on Airbnb, the cause is usually one of these: the update hasn't been processed yet, Airbnb rejected a photo, the gallery isn't set up by rooms, or the photos were changed directly on Airbnb. See below what to do in each case.

> \[!NOTE]
> **Everything in this article applies to listings with photo sync turned on** in **\[Channel Managers Dashboard > Airbnb > Settings > Content]**. **[Learn how to choose what to sync](/en-US/support/solutions/articles/36000112397_en_us-how-the-content-integration-between-stays-and-airbnb-works)**.

### **1. Photos are missing on Airbnb**

**The update hasn't been processed yet**

Photo updates are not instant. After you save the photos in Stays, the update goes into a queue and can take a few hours to show on Airbnb. Sending the update several times doesn't speed it up: each new update goes to the end of the queue.

**Airbnb rejected the photo because of its tag**

Some tags make Stays send the photo to Airbnb as proof of an amenity, and Airbnb may reject that photo. Examples that have happened:

* The wide home entrance tag on a photo that is inside a room. Airbnb rejects it with the error **room\_id must be null**. Switch to another tag, such as the wide doorway tag, and send the photos again.

* The accessible parking spot tag, which Airbnb put under review with no deadline. Meanwhile, the photo isn't added to the listing. Switch to another garage-related tag.

If the photo is still missing, contact Stays support and tell us the listing and which photos don't show.

### **2. Photos show out of order**

**The order inside each room**

In the photo tour, Airbnb arranges the photos of each room so they fit better on the screen, based on how many there are and their size. Because of this, some photos may show in a slightly different order from the one in Stays, even when the update is correct.

**The cover photo**

Stays sends the photo set as the cover to Airbnb as the first photo of the listing. Depending on your Airbnb account settings, the channel may show another photo it considers more attractive.

### **3. The photo tour doesn't show, or photos have no room**

The photo tour is the Airbnb gallery organized by rooms. For it to work with the photos sent by Stays:

1. **Set the gallery by rooms.** In **\[Channel Managers Dashboard > Airbnb]**, in the listing connection panel, change the photo gallery field to rooms and save. By default, Stays sends the photos without a room.
2. **Put the photos inside the rooms.** This is done in the listing's **\[Rooms]** tab. Photos that aren't in any room go to Airbnb without a room.
3. **Use the standard Stays room names.** They are marked with the 🌐 icon. A room whose name has no match on Airbnb isn't sent, and its photos stay out of the tour.

Airbnb only turns on the tour when at least 80% of the photos are in rooms or when every room has at least one photo.

### **4. I organized the photos directly on Airbnb and they changed**

With photo sync turned on, the Stays photos prevail. On the next update, Airbnb shows the photos and rooms that are in Stays, and what was done directly on Airbnb is replaced.

Choose one way to work:

* **Manage the photos in Stays:** keep the photos and rooms organized in Stays, with the gallery set by rooms, as in item 3.

* **Manage the photos on Airbnb:** turn off photo sync in **\[Channel Managers Dashboard > Airbnb > Settings > Content]**.

### **5. Repeated photos, or photos that aren't in Stays, show up**

Contact Stays support before deleting any photo, and send a screenshot of the listing on Airbnb.

> \[!WARNING]
> **Attention:** don't delete photos in Stays to try to fix Airbnb. A photo deleted in Stays is also deleted on Airbnb.
