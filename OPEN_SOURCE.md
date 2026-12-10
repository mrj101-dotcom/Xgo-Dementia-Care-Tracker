# Open Source — Garland Dementia Care Tracker

## Licence

MIT Licence — Copyright (c) 2026 Joel Garland.

Families and developers can use, copy, change and share this starter, with the licence kept in place. It is provided "as is", without warranty of any kind. See the full MIT text in a real release — this file is the licence note, not legal advice.

## How families can use it

- Try the demo first, together, before using anything like it for a real person.
- Change the demo person, safe zone and contacts in `config.example.json` — never put real personal details in a shared file.
- Keep it private — only family and carers who need to know.

## How developers can use it

- The API is standard-library Python only: `tracker_api.py`. No packages to install.
- Endpoints: `GET /health`, `GET /location`, `POST /safe-zone`, `POST /gps-location`, `POST /gps-home`, `POST /notify-next-of-kin`, `GET /alerts`. All GPS and notification endpoints are demo only — simulated coordinates, and `POST /notify-next-of-kin` returns a demo message without sending anything real.
- Run it locally: `python3 tracker_api.py --serve` (127.0.0.1:8766). Do not expose it to the internet as-is — it has no auth.

## How a real version would work

A real version would need, before it is used on a real person:

1. **Consent or legal authority** — the person's agreement, or a guardian / attorney, checked with a lawyer.
2. **A real GPS device** — for example a GPS watch or phone carried by the person, with its own app and account, following that device's rules.
3. **A real alert system** — one that actually contacts family, with their agreement, and is tested. In this starter, the geofence is the same idea in demo form: a home GPS location plus a radius in metres, and a "Notify Next of Kin" step that in a real version would send a real SMS / call / app alert to the next of kin — here it only returns a demo message and sends nothing.
4. **Privacy and security** — location kept private, encrypted, and only shared with family / carers who need it.
5. **Testing with real families and carers** — including people living with dementia, and dementia support professionals.

This starter does none of that by itself. It is a demo to learn from and build on, honestly labelled.
