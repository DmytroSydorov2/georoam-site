GeoRoam ("the app") is developed by the GeoRoam team ("we"). This policy
explains what data the app uses, what leaves your iPhone, and the choices
you have.

### 1. The short version

- Your journeys, routes, expenses, receipts, photos and settings are stored
  **on your iPhone** (and in your own iCloud backup, if you use one). We
  don't have a copy.
- There are **no accounts, no ads, no tracking, and no analytics SDKs**.
- A few features need a server. They use an **anonymous identifier** created
  by the app, not your name, email or Apple ID.
- Receipt and parking-sign photos, and the text of receipts (items, shop,
  country), are sent for AI recognition **only after you allow it**, and you
  can turn this off at any time.
- You can **delete everything we hold** from the app: Settings → Data
  Management → Delete My Data from the Server.

### 2. Data that stays on your iPhone

Location history and recorded routes, journeys and their statistics,
vehicles, expenses, receipts and their photos, parking sessions, folders,
reports you create, and app settings. This data is not sent to us. If you
delete the app, it is deleted with it (unless it is in your own backup).

**Apple Health.** If you allow it, the app *reads* steps, active energy,
heart rate and blood oxygen from Apple Health to show them in the app.
It never writes to Health. Health data is not sent to us or anyone else and
is never used for advertising or sold.

**Your car's plate number.** The plate number you save for a vehicle stays on
your iPhone. It is not shown on the Lock Screen, in the Dynamic Island or in
CarPlay, and the app does not send it to our server. If a plate is printed on
a ticket or receipt you scan with AI recognition, it is part of that photo
(see section 3), and we don't keep it.

### 3. Data that leaves your iPhone

| What | When | Sent to | Why | Kept |
|---|---|---|---|---|
| Anonymous app identifier | First use of a server feature | Our server (Supabase, Zurich, Switzerland) | To count your scans and apply your subscription | Until you delete your data |
| Receipt or parking-sign photo, and the text the iPhone read from it | Only when you scan with AI recognition **and** have allowed it | Anthropic (Claude API), through our server | To read the amount, items, place and parking rules | We don't keep the photo. Under Anthropic's terms as of 27 December 2026, API inputs and outputs are deleted within 30 days, except when needed to check Usage Policy violations or as required by law, and are not used to train models ([retention](https://privacy.claude.com/en/articles/7996866-how-long-do-you-store-personal-data), [training](https://privacy.claude.com/en/articles/7996868-is-my-data-used-for-model-training)). |
| The text of a receipt's items, the shop's name and the country — also for receipts imported from the tax service or shared as text, without a photo | After a receipt with items is saved, and for receipts saved earlier — in the background; in both cases only when you have allowed AI recognition | Anthropic (Claude API), through our server | To show clean item names and categories | We don't keep the text — only the record of the request (next row). Anthropic: as in the row above. |
| Report totals for AI conclusions: amounts, top places and shops, and the largest purchase (its shop and amount) — no items, coordinates or car number | Only when you ask for AI conclusions in a report **and** have allowed AI recognition | Anthropic (Claude API), through our server | To write the report's short conclusions | We don't keep them — only the record of the request (next row). Anthropic: as in the photo row above. |
| Record of an AI request: type, number of images, token count, cost, result code, time | Each AI request | Our server | Scan balance, billing limits, fault diagnosis | Until you delete your data |
| Approximate place search (coordinates and category) | When the app looks up nearby places | Geoapify, through our server | Names of nearby businesses | Search results are cached for 24 hours, not linked to you; the request counter is kept 2 days |
| The business's address printed on a receipt (street, house, city — the shop's or venue's address, **not your location**), the shop's name as printed (to find that shop near the address) and the centre of that city | When a scanned receipt has an address or a shop name (looked up first with Geoapify, then Apple Maps) | Geoapify, through our server | To put the receipt on the map at the right building | Search results are cached for 24 hours on our server, not linked to you, and kept on your iPhone; the request counter is kept 2 days |
| Subscription status from Apple (product, expiry, transaction ID) | When you buy or restore, and when Apple notifies of renewals or refunds | Our server | To give you the features you paid for | Until you delete your data |
| Live Activity push token and what the parking card shows at each moment (times, amounts, the stay's name — never the car's plate number) | When you start a parking timer with updates | Our server and Apple Push Notification service | To update the parking Live Activity on time while the app is closed | 2 days |
| App version and build number | With each request to our server | Our server | To keep the server compatible with your version and to tell you when an update is needed | Counted per day per version, not linked to you |
| Currency rates and fuel-price lookups | When you use currency conversion or fuel prices | frankfurter.dev, OpenVan.camp | Public reference data | No personal data sent |
| Ukrainian fiscal receipt link | Only when you open a receipt's tax-service QR link | cabinet.tax.gov.ua / check.checkbox.ua | To show the official receipt | Under those services' policies |

Apple services the app uses (Maps, Wallet, StoreKit, iCloud, push
notifications) are covered by Apple's privacy policy.

We do **not** sell data, share it for advertising, or combine it with data
from other companies. We do not track you across apps or websites.

### 4. AI receipt recognition — your choice

Before the first photo or receipt text is sent, the app asks for your
permission and explains what is sent and to whom. If you choose "Not Now", nothing is
sent and you can fill in receipts yourself. You can change your choice at
any time: Settings → Expenses → Receipt Recognition with AI. Our server also
refuses AI requests from an app that has not recorded your permission.

### 5. Deleting your data

Settings → Data Management → **Delete My Data from the Server** removes
everything listed in section 3 that is linked to your anonymous identifier:
scan history, scan balance (including unused free scans), subscription
records on our server, parking reminders and the place-search log. The
anonymous identifier itself is deleted too. Data on your iPhone is not
touched. **App Store subscriptions are not cancelled** by this — manage
them in Settings → [your name] → Subscriptions.


### 6. Children

GeoRoam is not directed at children under 13 and we don't knowingly
collect their data.

### 7. Where data is processed

Our server runs on Supabase in Zurich, Switzerland (a country with an EU adequacy decision). Anthropic and Geoapify
may process requests outside your country. We rely on these providers'
standard contractual safeguards.

### 8. Your rights

Depending on where you live (for example, under the GDPR), you may have
the right to access, correct, delete or export your data, and to complain
to a data-protection authority. Because the server data is anonymous, use
the in-app deletion above or contact us from the app so we can find your
records.

### 9. Changes

If this policy changes, we will update the date above and, for material
changes, tell you in the app.
