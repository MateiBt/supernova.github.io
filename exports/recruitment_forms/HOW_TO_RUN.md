# How to Build Both Supernova Guide Google Forms (30 Seconds)

Google Forms has no importable `.form` file format, so [`create_supernova_forms.gs`](./create_supernova_forms.gs) uses Google's official `FormApp` and `SpreadsheetApp` APIs to generate both live forms, wire conditional role branching, and attach two response Google Sheets automatically.

## Step-by-Step

1. **Open Google Apps Script:** Visit [script.google.com](https://script.google.com) while signed into the Google account that should own the forms (e.g., `contact.supernovaguide@gmail.com`).
2. **Create a project:** Click **New project**, delete the default empty `myFunction()` in `Code.gs`, and paste the full contents of `create_supernova_forms.gs`.
3. **Save & Run:** Press `Ctrl+S` (or `Cmd+S`), confirm `createAllSupernovaForms` is selected in the function dropdown at the top, and click **Run**.
4. **Authorize once:** Click **Review permissions** → choose your Google account → **Advanced** → **Go to Untitled project (unsafe)** → **Allow** (this only runs your own script on your own Google Drive).
5. **Copy your links:** Open the **Execution log** at the bottom of the screen. You will see:
   - **Form 1 — `Supernova Guide — Team Application (Marketing & Observational)`**
     - Public URL & Short URL (for link-in-bio, Instagram, and Discord)
     - Edit URL (admin view)
     - Linked Sheet: `Supernova Guide — Team Application Responses`
   - **Form 2 — `Supernova Guide — Anonymous Community Suggestions`**
     - Public URL & Short URL (strictly anonymous — no email collection, no login limit)
     - Edit URL (admin view)
     - Linked Sheet: `Supernova Guide — Anonymous Suggestions Responses`

## Quick Verification Checklist (After Running)

- Open each **Edit URL** once and confirm the form is **Published** with responder access set to **Anyone with the link** (required on Google Forms' newer publishing settings if auto-publish is restricted by account policy).
- On **Form 1**, click the eye icon (**Preview**) to verify that selecting `Marketing Team`, `Observational Team`, or `Both Roles` routes cleanly to its dedicated section and then straight to **Section 5 (Phase 2 — 10-Minute Interview: 5–9 January 2027)**.
- On **Form 2**, open the Public URL in an Incognito window to confirm zero sign-in prompt and zero email field.
- Paste both Public URLs into `exports/recruitment_instagram/captions.md` (and your `supernovaguide.com` / Linktree bio) before publishing.
