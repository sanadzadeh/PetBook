# PetBook | Mobile customer and staff

Little Urban Wolves | customer portal and owner workspace

## Run locally

Extract the ZIP. From the `Pet-Booking-System` directory, run:

```sh
python3 -m http.server 8000
```

Open these URLs in two tabs of the same browser profile:

- Workspace selection: http://localhost:8000/index.html
- Customer: http://localhost:8000/customer.html
- Staff: http://localhost:8000/owner.html

Use the same scheme, hostname and port for both tabs. Opening the HTML files directly with `file://` is not supported reliably because browser storage and origin policies differ. A static HTTPS host can also serve the project. Keep the directory structure intact.

## Test accounts

| Role | Email |
| --- | --- |
| Owner / staff | Direct access |
| Customer (Archie, 4 package credits) | emma.patel@example.com |
| Customer (Milo) | sarah.chen@example.com |
| Customer (Scout, assessment pending) | anna.nguyen@example.com |
| New customer | Any unused, syntactically valid email |

Customer login requires only a valid email address. There is no SMS delivery or identity verification. The owner workspace opens directly without authentication. The sample staff identity is used internally only. Customer separation is a frontend safeguard, not server-enforced security. Anyone with access to this browser can inspect or modify local records. Do not use real customer information.

## Architecture

`assets/js/database.js` opens one IndexedDB database (`little-urban-wolves-v4`) with a versioned business-record snapshot. Both portals read that snapshot. Read-write transactions protect customer bookings and credit deductions; owner changes use a revision check to prevent stale snapshots overwriting newer records. BroadcastChannel notifies other open tabs. A failed write is reported, not silently discarded. The last 300 activity entries are retained. Documents and report photos are kept in IndexedDB, rather than localStorage, with size/type checks. The snapshot design is intentionally small-scale; it is not a production relational database.

The shared snapshot contains customer and user references, pets, bookings, capacity rules, pricing, requests, package orders, documents, communications and activity. Assessment decisions and medical records are on pet profiles; daily care and report cards are on bookings. IDs link pet records, requests, certificates, payments and bookings. Credits reside on the pet record. Customer data is shown according to the signed-in customer's ID.

V4 starts from fresh illustrative records. Earlier localStorage data is deliberately not migrated. Reset replaces the current shared snapshot; it cannot resurrect the earlier event queue because v4 never reads that queue. Staff may export or import their v4 JSON snapshot via Settings; imported data is intended to come from a trusted v4 export, not an arbitrary external system.

## Main workflows

- Register a new dog and request an assessment; optionally attach a vaccination certificate. Staff confirm the visit and record assessment suitability. Staff verify vaccination expiry before daycare is eligible.
- Select an existing dog, reserve dates or repeat weekly. Both portals apply the same availability and eligibility rules. Pending requests reserve a place to prevent oversubscription. Half-day visits reserve a full capacity place.
- Review requests in Changes. Declined cancellations restore the previous booking status. Staff may cancel a booking and explicitly decide whether to return a package credit or record a refund.
- Request a package. Staff record payment before credits are granted. Full-day credits apply to eligible visits without add-ons or shuttle; additional services require a paid-at-centre booking. No actual payment is collected by the website.
- Submit a membership enquiry or behavioural request. Staff can accept or decline, respond, quote a membership amount and record payment to activate the membership. Membership billing and renewals are not automated.
- Submit vaccination certificates and profile changes for review. View visit report cards, photos and communications in the customer account. Owner SMS/email composition records messages locally only.
- Manage the day in Pets today, recording attendance, feeding, medication, activities and observations. Select a dog to open its inline detail panel.
- Manage shared rates, default capacity, individual date capacity and business closures in Settings. Existing bookings retain their agreed price if unchanged. The sample rates are inherited from the earlier project, not verified current business rates.

## Calendar and media

Statewide NSW public holidays for 2026 and 2027 are configured from https://www.nsw.gov.au/about-nsw/public-holidays (including additional Anzac Day and Christmas/Boxing Day observances; excluding bank holidays). Weekends are closed. Dates after 31 December 2027 are deliberately disabled pending a calendar update. Staff can add business closures. Assessment bookings are Tuesday–Friday; shuttle is unavailable Tuesdays.

The six generated pet portraits and existing generated welcome GIF are retained as illustrative media in `images/`. The GIF has the correct format and is no longer embedded in the HTML. The nonfunctional video player was removed. Replace generated media with authorised business photography before a real public launch.

## Verification

Run `node tests/rules.test.cjs` and `node tests/render.test.cjs` from the project directory. All 11 business-rule checks and 20 mocked-DOM page rendering checks passed during development. All active JavaScript files passed `node --check`. The mocked-DOM checks establish that the page templates execute; they do not establish accessibility, browser compatibility or successful storage writes.

`tests/browser_test.py` contains an end-to-end Playwright test for authentication, records, credit deductions, cancellations, packages, registration, certificates, persistence and reset. Install Playwright and Chromium to run it; adapt the executable path if necessary. The development environment launched Chromium but blocked navigation with `ERR_BLOCKED_BY_ADMINISTRATOR`. The full browser test therefore could not be completed. Run it locally before relying on the system.

## Limitations and next steps

This is a local demonstration. IndexedDB data stays within one browser profile and origin, and is not shared across phones, computers or browsers. Clearing site data removes records. There is no server/API, live SMS/email, integrated payment provider, real login or security boundary, automated billing, or accounting integration. No claim is made that the system is error-proof or WCAG-certified. Accessibility improvements include text contrast, removing the full-page live region, labelled inputs and visible focus, but a full accessibility audit remains outstanding.

`archive/` contains original customer HTML versions and the complete v3 ZIP. The active v4 pages are at the root. GitHub upload/deployment is not included.

## Version 6 operational improvements

- Customer calendar shows remaining daycare places. Fully booked open dates offer a full-day waitlist, with staff confirmation from Changes. Waitlist requests do not reserve capacity; eligibility and capacity are rechecked at confirmation.
- Quick check-in, collection and report-card controls on Pets today. Daily attendance list has a print layout.
- Collection alerts use the existing fixed collection times and Sydney time. Awaiting collection means within 30 minutes of scheduled collection or overdue. Medication alerts indicate unrecorded care for dogs with medication instructions, not a verified missed dose; there is no dose schedule. Vaccination alerts use a 30-day horizon.
- Package balances and memberships are visible on cards; global staff search covers dog, owner, email and phone.
- Editable SMS/email templates and per-booking change history. History records new changes from this release, not reconstructed older events. Staff actor is a generic label because the staff workspace has no login.
- Customer history separates upcoming and past/closed visits and displays the latest report card. Cancellation requests show their prior status on the staff side.
- Shuttle deadline is enforced at 2 pm Sydney time on the preceding calendar day, including daylight saving. Existing unchanged shuttle bookings can be edited after the deadline.
- No demo banners or guided sample prompts. The customer passwordless login and open staff dashboard are unchanged.

Testing: 17 business-rule tests and 21 mocked rendering checks passed; JavaScript syntax checks passed. See tests/results.txt. Full browser interaction testing was attempted but navigation was blocked by the execution environment (ERR_BLOCKED_BY_ADMINISTRATOR). Local persistence remains browser-specific; SMS, email and payment processing are simulated.

## Version 7 refinements

- Full dates are distinguished from closed dates; waitlist requests use an ordinary in-page dog selection form.
- Staff can confirm waitlist requests only when space exists, and approval rechecks capacity and eligibility inside the shared database transaction. No automatic promotion.
- Medication alerts read “Medication not yet recorded”. Quick visit actions sit above operational alert labels.
- The printable daily summary includes vaccination status and expiry.
- Customer passwordless login and direct staff access remain unchanged.


### v7.1 vaccination fix
Current or Due soon vaccination status now requires a valid recorded expiry date. Missing expiry is displayed explicitly; bookings and waitlist validation retain the vaccination requirement. Existing browser records are preserved.

## Mobile web application (v8)

Open `http://localhost:8000/customer.html`. No installation or service worker is required. The mobile page uses the same customer JavaScript, account flow and IndexedDB database as the desktop portal. It has persistent bottom navigation, larger touch controls, safe-area spacing and a single-column booking layout. Full screen is offered only if the browser exposes the Fullscreen API; iPhone Safari may retain its browser controls. The owner portal also adapts to viewport width. Different devices still have independent browser databases.


## Mobile workspace navigation

The root page offers Customer and Staff tiles. Both destinations use the original application scripts and shared IndexedDB records. Staff has fixed bottom navigation, an expandable Operations menu, responsive booking and profile lists, and inline pet details. Both interfaces have a Switch link to the root and optional full-screen control where the browser supports it. No app installation is required. The staff login remains open for illustrative data only.


## Responsive browser layout

The root retains Customer and Staff selection at every viewport width. Both portals switch automatically at 900 CSS pixels, with no redirect or device detection. Below that width they use compact app-style navigation; above it the customer uses a wide browser layout and the staff workspace restores its persistent sidebar, tables and side-by-side pet details. Resizing changes the presentation without resetting the current page or database. Customer email-only login and direct staff access remain unchanged.

The three application entry pages are index.html, customer.html and owner.html. The old mobile.html address redirects to customer.html for existing bookmarks.
