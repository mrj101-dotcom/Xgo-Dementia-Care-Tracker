# Xgo Dementia Care Tracker — Open Source / API, Family Use Only

**Price: US$49 — demo only, simulated GPS, no real GPS, no real tracking, no real alerts sent. Version 1.3.2.**

## What it is

A simple care tracker starter for families caring for a person with dementia — **with that person's consent, or with legal authority to act for them**.

It shows a demo map, a safe zone around home, alerts when the demo person leaves the safe zone, a family contact list, and an "I need help" button. It also has a GPS geofence: set a demo home GPS location (demo coordinates only, e.g. -26.6520, 153.0950) and a safe-zone radius in metres. When the demo person moves outside that radius, a large "OUT OF ZONE — Alex has left the safe zone" alert appears, with a "Notify Next of Kin" button that shows a demo message — no real message, call or alert is sent. It also has a small Python API so a developer can connect it to their own app.

## What's new in v1.3.0 (Dec 2026)

- **Separate pages, like a real app:** Tracker, Location, Contacts, Alerts, Settings, and Help are separate screens with a bottom navigation bar and Back buttons.
- **Settings page added:** text size, reset (back home, clear alerts), offline mode, and privacy.
- **Bug fixes:** the map dot now moves when a GPS check runs (it used to stay put); “Back inside” now resets the distance line; “Move outside zone” now lands outside whatever radius is set (it used a fixed offset that stayed inside a large radius); radius is now validated at both ends (50–5000 m).
- **Polished theme:** navy / teal / gold header and buttons, 18px body text, v1.3.0 version badge, offline-mode line.

- **Google Play readiness:** every app now has a Settings page (text size, reset, offline mode, privacy), a Help page, and an offline-mode indicator. Every button, page, and config was re-tested — see "Checks run (v1.3.0)" below.
- **Realistic look:** the visible UI no longer shows DEMO badges or banners, and uses plain, professional wording. The honest limits (what is sample data, what needs the buyer's own account or API key to go live, what the app does not do) are documented here in this README and in `API.md` — not in the UI.
- **Prices unchanged.**

## What it does

- `tracker.html` — single-file demo page, works offline, no account. Demo person "Alex" (made-up, no real person). Buttons: At home, In the garden, Leave safe zone (demo), Back inside, and a big red "I NEED HELP" button. GPS section: Set Home Location (demo lat/lon + radius in metres), Check Location (demo GPS), Move outside zone (demo GPS), and a "Notify Next of Kin" button that appears when Alex is out of zone.
- `tracker_api.py` — standard-library-only Python API. Endpoints:
  - `GET /health` — service status
  - `GET /location` — demo simulated location, plus demo GPS and geofence status
  - `POST /safe-zone` — change the demo safe zone
  - `POST /gps-location` — set a demo GPS location (demo coordinates only); returns distance from home and whether Alex is inside the geofence
  - `POST /gps-home` — set a demo home GPS location and radius
  - `POST /notify-next-of-kin` — demo only; returns what *would* be sent to the next of kin. **No real message, call or alert is sent.**
  - `GET /alerts` — demo alerts and demo notifications
  - Run `python3 tracker_api.py --demo` to test it, or `--serve` to run it locally on `127.0.0.1:8766`.
- `OPEN_SOURCE.md` — MIT licence note and how a real version would work.
- `config.example.json` — example settings only, no real personal data, no real location.

## What it does NOT do

- **It does NOT track a real person.** The location and GPS are simulated. No real GPS, no real-time tracking out of the box. Do not enter a real person's location.
- **It does NOT call emergency services, and it does NOT send a real alert.** "Notify Next of Kin" is a demo message only — no SMS, call, email or alert is sent. If someone is in danger, call **000** in Australia, and tell a trusted person near you.
- It is **not a medical service**, not a doctor, nurse or counsellor, and not a replacement for care, a support worker, or a carer.
- **No face recognition, no biometric data.** No camera, no face or voice identification, no fingerprint or iris scanning. No biometric data is collected.
- It does not collect, store or send any real personal data or real location.
- No guarantee of safety, accuracy, or results.

## Consent and safety — please read this first

Only use a tracker like this for a real person if:

1. That person has agreed to it, **or** you have legal authority to act for them (for example, as a guardian or attorney — check this with a lawyer, it is different in every state).
2. You have told them clearly what it does, who can see it, and when.
3. You keep the location private — only family / carers who need to know.
4. You still check on them in person. A tracker does not replace care.

If you are not sure about consent or legal authority, do not use it on a real person. Ask a lawyer, a doctor, or a dementia support service first. In Australia, Dementia Australia (1800 100 500) can point families to help.

## How to use the demo

1. Unzip the product.
2. Open `tracker.html` in a browser.
3. Tap "Leave safe zone (demo)" — you will see the large OUT OF ZONE alert and the "Notify Next of Kin" button. Tap it to see the demo notification message (no real message is sent). Tap "Back inside" to clear it.
4. In the GPS section, tap "Set Home Location" (demo coordinates -26.6520, 153.0950, radius 200 m), then "Move outside zone (demo GPS)" — the same OUT OF ZONE alert appears, with the distance in metres.
5. Tap "I NEED HELP" — it shows what to do in a real emergency. It does not make a real call.
6. For the API: `python3 tracker_api.py --demo`

## Open source

See `OPEN_SOURCE.md`. MIT licence — families and developers can use, change and share it, with the licence kept in place.

## Checks run (v1.3.0)

- JavaScript syntax checked with `node --check` on the script extracted from the HTML file — passed.
- Every button clicked in a jsdom test on 10 Dec 2026 — 19/19 buttons passed, no errors; 21/21 checks passed (6 pages, GPS + notify + reset flows, static rules). Tracker API: `python3 tracker_api.py --demo` passed, `--version` prints 1.3.0, and the local server passed 7 endpoint checks (GET /health, GET /location, POST /gps-location, POST /notify-next-of-kin, GET /alerts, 404 on an unknown route, bad-JSON handling).
- Every page reachable from the bottom navigation and every Back button — passed.
- Checked for outside requests in the HTML: no `http://`, `https://`, `<link>`, `<img src>`, `fetch`, or geolocation — passed.
- Checked the visible UI has no DEMO badge or banner — passed. Honest limits stay in this README and in `API.md`.
- Config validated as JSON, version 1.3.0, no real keys — passed.
- Re-zipped and verified with `unzip -t` — passed.

## What's new in v1.3.2 (Dec 2026)

- Gemini upgraded to Gemini 3: default model `gemini-3.8-flash` (1,048,576 token context, 64,000 token output, multimodal text/image/audio/video), pro option `gemini-3-pro`. No Gemini 5 exists as of Dec 2026. Prices and honest limits unchanged.

## What's new in v1.3.1 (Dec 2026)

- **Gemini-ready:** optional Google Gemini support (see below). The app still works fully offline as a demo with no key.

## Gemini (optional — buyer's own key)

With a key, Gemini can summarise the day's care notes and routine in plain language for family, and help draft gentle reminder wording. It never tracks a real person and never gives medical advice.

Gemini is Google's multimodal AI — Gemini 3.8 Flash by default (text/image/audio/video in, 1,048,576 token context, 64,000 token output), with Gemini 3 Pro as the pro option. To use it, the buyer gets their own free key from Google AI Studio (https://aistudio.google.com) and puts it in `GEMINI_API_KEY` or the `gemini` block in `config.example.json` — no key is included, and the placeholder is empty on purpose. Full details: GEMINI.md.

No Gemini 5 exists as of Dec 2026 — latest is Gemini 3.8 Flash / Gemini 3 Pro. Updated Dec 2026.

**Honest limits:** Xgo does not beat Gemini on raw capability, model size, or scale. What this product offers instead: a simple offline demo, a one-off price with no subscription, and an app made to help people. Gemini is a separate Google service with its own terms, pricing and limits.

Gemini is optional and the app works offline as a demo without it. No medical advice is given, and no personal data is sent to any API by default.

## Future-proofing

Standard library only, no external packages, offline demo, no hardcoded keys, version 1.3.2. If a platform changes its API, update the API file only — the demo page does not depend on any outside service.
