# PetBook

Business management software for pet care businesses, with a free customer booking app. The initial focus is dog daycare.

**[Open the live demonstration](https://sanadzadeh.github.io/PetBook/)**

This repository is an interactive prototype, not a production service. Little Urban Wolves is the demonstration daycare; other providers and records in the consumer app are illustrative.

## Workspaces

| Workspace | Live demonstration | Purpose |
| --- | --- | --- |
| Launcher | [index.html](https://sanadzadeh.github.io/PetBook/) | Select one of four workspaces |
| Customer | [customer.html](https://sanadzadeh.github.io/PetBook/customer.html) | Centre-branded bookings, dog profiles, packages and account |
| Staff | [owner.html](https://sanadzadeh.github.io/PetBook/owner.html) | Little Urban Wolves daily operations and administration |
| PetBook App | [app.html](https://sanadzadeh.github.io/PetBook/app.html) | Connected-provider customer companion app |
| Business Case | [business.html](https://sanadzadeh.github.io/PetBook/business.html) | Product, competitors and development plan |

The customer and staff portals adapt at 900 CSS pixels, with top pill navigation on the customer website and bottom navigation on the mobile staff portal. The launcher is responsive. The consumer app uses a mobile-first, narrow layout on all screen sizes. The legacy `mobile.html` redirects to `customer.html`. No installation is required. Full screen controls on the operational portals depend on browser support.

## Run locally

Clone or download this repository, then run from its root directory:

```sh
python3 -m http.server 8000
```

Open http://localhost:8000/ and select a workspace. For customer/staff workflow testing, open both portals in separate tabs of the same browser profile using the same scheme, hostname and port. Direct `file://` access is not reliably supported for those portals. Keep the directory structure intact.

## Consumer app

The standalone `app.html` contains its own HTML, CSS and JavaScript. It demonstrates a single consumer account across two initially connected illustrative daycare centres: Little Urban Wolves and Harbour Paws Daycare. Existing sample booking and message relationships from earlier versions are retained.

- Home: swipe between connected providers, view upcoming bookings, package balances and updates.
- Daycares: view connected providers and their details. No public directory, search for new businesses or favourites. In production, businesses would invite customers; the demo uses illustrative connections.
- Bookings: choose a dog, session and weekday date, review payment options, confirm or request an assessment, and cancel visits.
- Messages: separate centre conversations and simulated notifications.
- Account: edit the profile, manage dog details and vaccination expiry, inspect provider-specific credits and reset sample data.

The app starts with Emma Patel and Archie as sample records. Each centre retains its own approval and package balance. Booking using a full-day package deducts a credit, and cancellation restores it in the simulation. Unapproved dogs require a centre-specific assessment.

**Data boundary:** The app uses its own localStorage key (`petbook-consumer-demo-v1`), separate from the operational IndexedDB. It does not synchronise bookings, capacity, approvals, messages or payments with the customer or staff portals. Availability and provider details are illustrative. No real booking, assessment, payment or message is transmitted.

## Business case

PetBook is business management software for pet care businesses, with a free customer app. It takes inspiration from Fur IQ, PropertyMe and HotDoc. The initial focus is dog daycare.

Businesses would manage bookings, availability, staff access, pet and customer records, care records, payments and reporting. Businesses invite their existing customers to use the companion app. Customers can manage their connected providers and book through the app or a link on the provider's website. Public business discovery is outside the initial scope. Both interfaces would use a common secure backend in production. The current prototypes do not provide that shared production backend or live payment processing.

The proposed model is a monthly business subscription without PetBook booking commissions; payment gateway fees may apply. Pricing and willingness to pay remain untested.

The [Business Case](https://sanadzadeh.github.io/PetBook/business.html) retains competitor pricing, consumer app comparisons and a direct Fur IQ comparison. Existing competitors already provide similar functionality. PetBook aims to offer a simpler alternative, with fewer features, dependable core workflows and less administration. Every feature must justify its development, maintenance, testing, support and security costs. Avoid unnecessary data collection and dependencies; no device location, tracking or embedded maps are planned. External directions links suffice. Simplicity reduces potential exposure but does not replace secure engineering. The next steps are operator interviews, competitor benchmarking, production development and paid pilots.

## Operational portals: Little Urban Wolves

PetBook workspace navigation sits above the separate daycare website header, which contains login and a full screen icon where supported. Homepage service descriptions are based on the actual [Little Urban Wolves website](https://littleurbanwolves.com.au/our-services/); the existing illustrative GIF is displayed without cropping. This is an independent demonstration, not the business's official website.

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

## Operational refinements

- Untouched demonstration bookings refresh to the current operating period when reopened. Staff opens on today if booked, otherwise the next populated date (or latest recorded date if all are past). Weekend and holiday closures remain intact. Edited records are preserved and manually selected empty dates remain empty.

- Customer calendar shows remaining daycare places. Fully booked open dates offer a full-day waitlist, with staff confirmation from Changes. Waitlist requests do not reserve capacity; eligibility and capacity are rechecked at confirmation.
- Quick check-in, collection and report-card controls on Pets today. Daily attendance list has a print layout.
- Collection alerts use the existing fixed collection times and Sydney time. Awaiting collection means within 30 minutes of scheduled collection or overdue. Medication alerts indicate unrecorded care for dogs with medication instructions, not a verified missed dose; there is no dose schedule. Vaccination alerts use a 30-day horizon.
- Package balances and memberships are visible on cards; global staff search covers dog, owner, email and phone.
- Editable SMS/email templates and per-booking change history. History records new changes from this release, not reconstructed older events. Staff actor is a generic label because the staff workspace has no login.
- Customer history separates upcoming and past/closed visits and displays the latest report card. Cancellation requests show their prior status on the staff side.
- Shuttle deadline is enforced at 2 pm Sydney time on the preceding calendar day, including daylight saving. Existing unchanged shuttle bookings can be edited after the deadline.
- No demo banners or guided sample prompts. The customer passwordless login and open staff dashboard are unchanged.

### Subsequent refinements

- Full dates are distinguished from closed dates; waitlist requests use an ordinary in-page dog selection form.
- Staff can confirm waitlist requests only when space exists, and approval rechecks capacity and eligibility inside the shared database transaction. No automatic promotion.
- Medication alerts read “Medication not yet recorded”. Quick visit actions sit above operational alert labels.
- The printable daily summary includes vaccination status and expiry.
- Customer passwordless login and direct staff access remain unchanged.


### v7.1 vaccination fix
Current or Due soon vaccination status now requires a valid recorded expiry date. Missing expiry is displayed explicitly; bookings and waitlist validation retain the vaccination requirement. Existing browser records are preserved.

## Repository structure

| Path | Purpose |
| --- | --- |
| `index.html` | Four-workspace launcher |
| `customer.html`, `owner.html` | Responsive operational portals |
| `mobile.html` | Legacy redirect |
| `app.html` | Standalone consumer prototype |
| `business.html` | Product plan and competitor comparisons |
| `assets/css/` | Launcher, operational and business case styles |
| `assets/js/` | Operational scripts and shared IndexedDB layer; historical business model script retained but unused |
| `data/` | Illustrative settings, seed records and email-only demo session flow |
| `images/`, `assets/paw.svg` | Demonstration media and favicon |
| `tests/` | Operational rules, mocked rendering and browser tests |
| `archive/` | Original HTML versions and previous ZIP |

## Verification

From the repository root:

```sh
node tests/rules.test.cjs
node tests/render.test.cjs
```

Historical operational verification reported 17 business-rule tests and 21 mocked rendering checks passing (see `tests/results.txt`). These checks were not rerun for this README update.

The consumer app was checked for JavaScript syntax, mocked rendering of all five screens, booking creation, package credit deduction and restoration, assessment gating and message read state. These were development checks using a simulated DOM, not full browser or integration tests.

`tests/browser_test.py` contains an operational end-to-end Playwright test. Install Playwright and Chromium and adapt the executable path if required. Earlier full browser testing was blocked by the environment (ERR_BLOCKED_BY_ADMINISTRATOR). Full browser interaction, accessibility, device compatibility and multi-portal integration testing remain outstanding.

## Production requirements and limitations

GitHub Pages provides public static hosting. The business case is public and has no passcode. The operational customer email-only session and open staff access are not real authentication. Do not enter real customer, animal or payment information.

Operational records remain in one browser profile and origin; consumer app records are stored separately. Clearing browser data removes local records. There is no shared backend, live SMS/email, payment integration, automated billing, accounting integration or verified security boundary.

Production would require secure multi-tenant storage, real authentication and permissions, transactional capacity across devices, privacy controls, audit records, tested migration, backups, monitoring, payment integration and dependable support. The prototype has no verified production reliability or accessibility certification.

