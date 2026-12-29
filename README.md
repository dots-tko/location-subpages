# TKO Suites – location sub-pages redesign (Dec 28, 2026)

Isaac's Dec 23 request: redesign the location sub-pages to match the new Orlando location page.

Figma: https://www.figma.com/design/Eh9GU2HS3hnAPfbD88l08s (page "Location sub-pages")
Each row: CURRENT live page (desktop, phone) on the left, NEW design (desktop 1440, phone 390) on the right, plus a notes panel.

## Pages
- index.html – start page linking the four designs
- office-detail.html – tkosuites.com/location/Orlando/offices/suite-200-40
- private-offices.html – tkosuites.com/location/Orlando/private-offices
- virtual-office.html – tkosuites.com/location/Orlando/virtual-office
- meeting-rooms.html – tkosuites.com/location/raleigh/meeting-rooms

## Editing
- Content lives in build.py. Run `python3 build.py`.
- Header and footer are copied from ~/Documents/tko-orlando-location/index.html at build time; css/nav.css and css/page.css are copies from that page; css/sub.css is new.
- figma-export/ and current-live/ are local-only working files (not in git).
- figma-export/ holds self-contained HTML (desktop + phone) that was sent to Figma with html_to_figma.
- current-live/ has screenshots and text of the live pages (Dec 28, 2026).

## Open items
- Raleigh text / WhatsApp numbers unknown (placeholders in links).
- Designs use 407-377-7065 / 516-430-6957 for Orlando; live pages use tracking numbers from the live data.
- Suite 200-40 has no photos yet (building photos used).
- Two-tone header logo still needs approval (same as the Orlando page).
