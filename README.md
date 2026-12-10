# PetBook

Digital infrastructure for independent pet care businesses. PetBook is a B2B subscription platform: businesses pay for booking and operational software, while pet owners use a free consumer app. Daycare is the initial service vertical, with grooming, boarding and training as potential later modules. The strategic ambition is an IGA-inspired network of affiliated independent pet care businesses supported by PetBook's own operational technology.

**[Open the live demonstration](https://sanadzadeh.github.io/PetBook/)**

This repository is an interactive prototype, not a production service. Little Urban Wolves is the demonstration daycare; other providers and records in the consumer app are illustrative.

## Workspaces

| Workspace | Live demonstration | Purpose |
| --- | --- | --- |
| Launcher | [index.html](https://sanadzadeh.github.io/PetBook/) | Select one of four workspaces |
| Customer | [customer.html](https://sanadzadeh.github.io/PetBook/customer.html) | Centre-branded bookings, dog profiles, packages and account |
| Staff | [owner.html](https://sanadzadeh.github.io/PetBook/owner.html) | Little Urban Wolves daily operations and administration |
| PetBook App | [app.html](https://sanadzadeh.github.io/PetBook/app.html) | Multi-centre consumer experience |
| Business Case | [business.html](https://sanadzadeh.github.io/PetBook/business.html) | Strategy, competition and commercial validation |

The customer and staff portals adapt at 900 CSS pixels, with compact bottom navigation on mobile and wider layouts on desktop. The launcher is responsive. The consumer app uses a mobile-first, narrow layout on all screen sizes. The legacy `mobile.html` redirects to `customer.html`. No installation is required. Full screen controls on the operational portals depend on browser support.

## Run locally

Clone or download this repository, then run from its root directory:

```sh
python3 -m http.server 8000
```

Open http://localhost:8000/ and select a workspace. For customer/staff workflow testing, open both portals in separate tabs of the same browser profile using the same scheme, hostname and port. Direct `file://` access is not reliably supported for those portals. Keep the directory structure intact.

## Consumer app

The standalone `app.html` contains its own HTML, CSS and JavaScript. It demonstrates a single consumer account across four illustrative daycare centres: Little Urban Wolves, Harbour Paws Daycare, The Dog Yard and Fern & Fetch.

- Home: swipe between saved providers, view upcoming bookings, package balances and updates.
- Explore: search by name or suburb, filter providers, save favourites and inspect centre details.
- Bookings: choose a dog, session and weekday date, review payment options, confirm or request an assessment, and cancel visits.
- Messages: separate centre conversations and simulated notifications.
- Account: edit the profile, manage dog details and vaccination expiry, inspect provider-specific credits and reset sample data.

The app starts with Emma Patel and Archie as sample records. Each centre retains its own approval and package balance. Booking using a full-day package deducts a credit, and cancellation restores it in the simulation. Unapproved dogs require a centre-specific assessment.

**Data boundary:** The app uses its own localStorage key (`petbook-consumer-demo-v1`), separate from the operational IndexedDB. It does not synchronise bookings, capacity, approvals, messages or payments with the customer or staff portals. Availability, distances and provider details are illustrative. No real booking, assessment, payment or message is transmitted.

## Business case

PetBook's paying customers are independent pet care businesses; pet owners are end users. Providers retain their own branding, pricing, customer relationships and responsibility for service delivery. The free app supports the operator subscription rather than functioning as a commission-driven marketplace.

The initial product is booking and operational software for professional daycare. Existing provider websites would connect through booking links or embedded widgets, with the app and website feeding the same provider records in production. Website maintenance is not required; configurable branded landing pages are a possible option for providers without a website. Payments would use existing gateways such as Stripe or PayPal, subject to integration and provider terms. PetBook does not intend to hold customer funds or operate escrow.

Strategic references: PropertyMe for subscription-funded operational infrastructure, HotDoc for provider-linked consumer booking, Airtasker for discovery without adopting its transaction model, and IGA for the longer-term ambition of independent businesses sharing infrastructure and a recognisable digital brand. These are analogies, not affiliations.

The proposed commercial model includes a flat monthly facility fee and a one-time onboarding/migration fee. No booking commission is assumed. Optional payment income, website services, marketing, content, data licensing and adjacent services are outside the initial product scope.

### Brand and network strategy

The software is the entry point; the affiliated independent business network is the strategic objective. PetBook would control its core software, operational architecture and data governance rather than rely on a competing pet care platform, while integrating established cloud and payment providers. Independent operators retain ownership, local identity, prices and responsibility for care. A future voluntary affiliation programme could establish shared branding and enforceable digital customer experience standards, subject to operator willingness, consumer recognition and appropriate governance.

Conditional later services could include collective purchasing, insurance arrangements, shared marketing and administration, as well as content and separately licensed research datasets. These are opportunities for validation, not current offerings. No franchise, mandatory rebranding or care accreditation is assumed. Control of technology does not confer ownership of customer information.

### Competitive landscape (December 2026)

Direct competitors already overlap with PetBook's proposed model. [Fur IQ](https://www.furiq.io/for-business) advertises operations, a free consumer app, marketplace and content tools; its [published pricing](https://www.furiq.io/pricing) combines subscription tiers with transaction fees. [Petboost](https://petboost.com.au/business/features/mobile-app-experience/pet-owner-app/) offers Australian multi-service operations and mobile web customer accounts. [Whisko](https://www.whisko.com.au/) combines regional pet service discovery with a [grooming merchant platform](https://business.whisko.com.au/). [BamChi](https://bamchi.com/for-businesses) offers booking links and consumer discovery with a marketplace payment model. [Gingr](https://gingr.pet/pet-parent-mobile-app), [PetExec](https://www.petexec.net/features/mobile-app) and [MoeGo](https://help.moego.pet/en/articles/14075819-pet-parent-portal-overview) also provide customer booking interfaces and operational software.

Fur IQ also advertises back-office booking and calendar management, customer and pet records, staff accounts and job allocation, payments, invoicing, compliance forms, analytics, messaging and automated content. Its full technical backend, accounting/payroll, specialist daycare workflow depth and reliability remain unverified. Its commercial intelligence ambitions overlap with PetBook's data strategy. No IGA-style affiliation arrangement has been established from the reviewed material; absence of evidence is not proof of absence.

The consumer app is not a differentiator. Fur IQ and BamChi offer native apps with public discovery; [Petboost](https://petboost.com.au/for-pet-owners/) offers mobile web booking and public discovery; Whisko offers web discovery. Gingr and PetExec provide facility-oriented native apps, and [MoeGo](https://help.moego.pet/en/articles/15360094-share-moego-pet-parent-app-with-your-clients-alpha) provides an invitation-based app for enabled businesses. Public discovery is not established for the latter three; Pet Manager's consumer interface remains unverified. PetBook itself is a responsive web prototype with illustrative providers, not a live network.

PetBook has no demonstrated competitive advantage. Potential differentiators are transparent subscription pricing without a PetBook percentage booking fee, reliability, low-friction migration and usability. A recognised network and licensed research datasets remain conditional longer-term opportunities, not existing competitive barriers. None is yet demonstrated as a durable advantage. The Business Case includes a sourced competitor comparison and validation gates for hands-on benchmarking, total cost, operator interviews and paid pilots. Vendor-advertised features and pricing do not establish adoption, profitability or comparative quality; earlier supplied price estimates remain unverified.

Competing platforms can coexist if enough operators and consumers value distinct propositions. The Hinge/Tinder/Bumble analogy illustrates coexistence, not evidence of adequate market size. PetBook must demonstrate viable local network density, repeat bookings, willingness to affiliate and incremental value rather than assume it must dominate the national market.

### Expansion roadmap

1. Launch reliable daycare booking and operations, including provider website integration.
2. Validate and add service-specific modules for grooming, boarding, training and other pet care businesses.
3. Pilot voluntary affiliation, co-branding and shared digital standards across independent providers; validate network density, customer recognition and optional shared business services.
4. Consider managed content, specialised pet care datasets and research licensing only if capital and buyer demand justify separate investment. Explicit permissions, licensing rights and standalone profitability would be required.

PetBook is not initially a digital agency or a franchise. The shared brand ambition concerns the digital experience; any care-quality accreditation would require separate standards and oversight. None of the future phases is represented as delivered functionality.

### PetBook Data & Research (conditional strategic opportunity)

The longer-term network could support voluntary, purpose-specific collection of pet care demonstrations using camera-equipped glasses or other approved equipment. Participating providers could receive discounted or free software under a separate agreement. Ordinary subscriptions do not require recording, and workers must be free to decline or withdraw without penalty.

Potential uses include research into animal behaviour and welfare, pet product studies, AI and robotics datasets, and approved educational or promotional content. PetBook would license rights-cleared data or content to third parties rather than assume it must train robots itself. Research licensing and public media require distinct permissions; operational records are not automatically available for resale.

Collection economics would need to account for foregone subscription revenue, equipment, storage, processing and compliance costs. Validate buyer demand, usable yield, licensing rights, consent, workplace surveillance and privacy requirements, animal welfare, security and unit economics in a separately funded pilot with specialist advice.

No collection programme, dataset, buyer or research partnership currently exists.

### Funding approach

Lean founder-funded validation is the preferred starting point; equity-funded growth is an alternative subject to paid demand and viable unit economics. No financial projections, funding amounts or valuations are presented. Research and content activities require separate funding and validation.

Proposed strategy: validate operator demand and willingness to pay through interviews and pilot commitments, demonstrate reliability and retention, and scale only when unit economics support it. A strategic acquisition is a possible outcome, not an assumed exit. No actual customers, revenue, funding commitments or buyer interest are claimed. Market estimates remain supplied and unverified; competitor descriptions use linked public vendor sources with historical estimates identified separately.

## Operational portals: Little Urban Wolves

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
| `business.html` | Commercial strategy and competitive analysis |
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

