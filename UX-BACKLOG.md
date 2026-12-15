# BryantHayden.com UX backlog

## Sprint 3 · Navigation and page flow

- **R09 and C03 · Navigation** — Keep four main destinations visible on mobile and mark the parent section on detail pages.
- **C01 · Professional journey** — Lead with the timeline and link accomplishments to case studies.
- **C02 · Homepage** — Feature Laser Etcher Modernization and Plant Floor Visibility alongside the existing impact links to SUDS and IIoT.
- **B01 · Contact Me** — Link the homepage introduction to a dedicated contact section with email, LinkedIn, contact card and résumé actions. No form or new data collection.

## Sprint 4 · Interaction and accessibility

- Supported browsers use a 160 ms crossfade between pages when visitors have no reduced-motion preference.
- All four project diagrams expand into a scrollable dialog. Keyboard users can tab into the diagram, pan with arrow keys and close with Escape.
- Case studies open an email draft with the project title in the subject. The homepage and contact cards provide a copy action with a manual fallback.

## Sprint 5 · Case studies and credentials

- **S5-01 through S5-05** — Constrain the case study grid, keep long code samples independently scrollable by keyboard, split dense explanations into paragraphs and link the lead metric to Results.
- **S5-06 through S5-10** — Show the entire Ignition certificate with a zoomable viewer and original PDF link. Expand details in the page flow on both grids. The other four credentials have no public document attached.
- **Validation** — Chromium layout checks covered ten widths from 320 to 1440px. Recheck on iPhone Safari before release, especially portrait and landscape zoom.

## UX review

- **First visit** — The original split portrait remains. Phone visitors can use labeled links or swipe, and the role is visible earlier.
- **Engineering review** — The homepage highlights two projects and links impact figures to evidence. The journey now follows career milestones. The gallery remains the complete project index.
- **Contact and résumé** — A visitor can reach the PDF at the top of the résumé or email directly from a project. Contact options stay available without a phone number.
- **Remaining validation** — The browser review covers responsive layout and keyboard interactions. Real-device testing with a screen reader and participant timing against the original usability targets are still open.

## Standing requirements

- **B02 · Phone privacy** — Keep personal phone numbers out of the site at all times, including hidden markup, metadata, contact links, vCards, PDFs and other downloads. Check replacement files before publishing. Sprint 1 removes the current references locally. Verify published pages and downloads after deployment.

## Sprint 6 · Visual polish and editorial review

- **S6-01 to S6-03** — Align the homepage sections, replace the boxed skills and case study sections with open layouts, and introduce each project with role, challenge, solution, impact and technology.
- **S6-04 to S6-07** — Use fluid headings, fit entire project images into consistent frames, align keyboard and hover feedback, and describe engineering decisions in the first person. Keep forecasts separate from delivered outcomes.
- **S6-08 · Browser review** — Checked the 13 content routes in Chromium at 12 widths from 320 to 1440px. The mobile axe-core scan found no outstanding automated violations on these routes. The remaining route redirects to Beyond work.
- **S6-08 · Physical device review pending** — On iPhone Safari, use VoiceOver to navigate the project headings and summary, follow View results and return, pan the code and diagram without shifting the page, and open the Ignition certificate. Check zoom, rotation and focus after closing. Repeat the navigation with larger text and Reduce Motion enabled.
