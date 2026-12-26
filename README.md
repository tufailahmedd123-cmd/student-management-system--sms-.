# Student Management System (SMS)

A browser-based **academic management learning prototype** for demonstrating student records, basic administration and dashboard workflows. This is a portfolio project and is not a production student-information system. The screenshots and tests use strictly fictional data.

## Project overview

The repository contains a static HTML/CSS interface and vanilla JavaScript application logic. Chart.js provides visual reports. The original repository README is an AI Studio export; this proposed documentation describes the application as inspected and tested, without claiming unaided authorship.

## Modules

- Academic dashboard and enrollment chart.
- Student registration, search, filtering, editing, and CSV export.
- Faculty, departments, classes, attendance, examination schedule, results, fee, timetable and report views.
- Client-side storage, demo sign-in, backup controls, and theme support.

The dashboard and student-registration/export workflow are verified by the checks below. The other modules are present in code/interface but not comprehensively tested.

## Run locally

Use a clean browser profile and Python 3. From the repository root:

```bash
python -m http.server 8000
```

Open http://localhost:8000 and choose the built-in Admin demo autofill button. Select **Login to System**. The original page uses external CDN libraries/fonts; an internet connection may be required for full rendering. Never enter real personal information or passwords. For portfolio screenshots, use only fictional test data in an isolated browser. Do not reset or overwrite somebody else's local data.

## Local smoke-test results

Source revision: `4f0caad` | date: 26 December 2026.

- Demo administrator sign-in and academic dashboard rendered.
- Added fictional student DEMO-005.
- Confirmed record persisted after page reload.
- Exported CSV and confirmed fictional ID was included.
- JavaScript syntax check passed.

The test browser supplied synthetic records and blocked external services/images; locally cached static assets supported rendering. This is a limited functional smoke test, not certification.

## Limitations

- Static client-side app using localStorage and demo-only login; do not use for real education records or authentication.
- No server-side authorization, secure database, audit trail, or production privacy guarantees were established.
- Default demonstration records have not been certified as fictional; replace them with explicitly fictional records before any public demo and do not use real contact details or photographs.
- Validate other modules and accessibility, use secure server-side authentication and authorization, and build automated tests before production use.

## Source

https://github.com/tufailahmedd123-cmd/student-management-system--sms-.

Review copy only. No GitHub or social-media changes made.

## Proposed test addition

`SMOKE_TEST.py` is a private-review reproducible test harness: install Python Playwright and Chromium, supply the local Chart.js 4.4.7 UMD file and Font Awesome 6.6.0 CSS/webfonts cache, and run `python SMOKE_TEST.py <source-directory> --chart-js <chart.js> --font-awesome-dir <font-cache>`. It seeds an isolated browser with synthetic records, blocks external network requests, captures screenshots, and checks add/persist/export behavior. No existing live/local records are touched.
