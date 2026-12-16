# CSE Mastery 2.1 update

Export your progress first. Replace all six files in the repository root and redeploy. Keep existing mathjax.js, requirements.txt, render.yaml, and Firebase settings/rules.

Notebook: up to 12 notes, compact vector strokes, approximately 130,000 serialized characters total; shares the existing progress snapshot and its 850 KB sync limit. Export important notes separately. Pointer pressure depends on hardware/browser. Hidden during independent assessments.

Math: visually hide MathJax assistive MathML, preserving accessibility; adjacent duplicate formula handling and plain text fallback.

Flashcards: randomized eligible selection without repeats within a session; due dates retained.

Words to operations: 15 phrase guides and 16 additional questions. Shortcut examples independently written; creator links are related learning resources, not claims of exact transcription or endorsement.

Tests: Chromium in-page harness verified MathJax duplication fix, mouse drawing, note tabs, state normalization, 20 distinct random cards, word matching, exam lockout, tablet viewport. Live Firebase/Groq and physical Apple Pencil not tested.

# CSE Mastery 2.0 — Mastery update

## Update your existing Render deployment

1. Export study progress in Settings before updating. Keep your existing URL.
2. Extract this ZIP. Upload all six files at the root of your existing GitHub repository, replacing matching files. Keep your existing mathjax.js, requirements.txt, firestore.rules and render.yaml. Do not upload the ZIP itself.
3. Commit changes; Render should automatically deploy. Otherwise choose Manual Deploy → Deploy latest commit.
4. Keep Firebase, Groq, YouTube and Render environment variables unchanged. No new paid services or security rules are required. Your existing Gmail reminder script is unchanged.
5. Test sign-in, cloud sync, the AI tutor, topic practice, and a mock on your deployed site. If a cached interface appears, hard refresh. If progress is missing, check the signed-in account and backup before importing. Do not reset progress to troubleshoot.

### Version 2.0 changes

- 29 topic pages, 1,292 study questions, 700 flashcards, and five separate 150-item mock forms (750 reserved items). Prior question IDs are preserved. Study data includes topic guidance and numerical equation translation, plus 20 dedicated translation questions.
- Guided practice records assistance. Independent topic assessment requires at least 90%; mastery also requires a retention assessment at least 24 hours later. New items are preferred, but some items may recur. These are training metrics, not official CSC scores.
- Five-option mock questions, 190-minute countdown, no in-exam hints, a printable booklet/answer sheet, and a simulated weighted report (Verbal 30%, Numerical 30%, Analytical 35%, General Information 5%). Exact 2027 subject weights, difficulty and official raw-score conversion are not verified. Practice allocations are 50/40/40/20 verbal/analytical/numerical/general. The 20-item descriptive questionnaire is not simulated.
- No exact duplicate mock prompts or exact overlap with practice prompts. Some questions reuse underlying templates or concepts. Cards have unique fronts but some test the same concept. The bank has not had an independent academic review.
- AI tutor removes exact repeated paragraphs/blocks, supports math fences, and prompts for explicit fractions. It cannot reliably repair an ambiguous number string when the AI has omitted fraction separators. Live responses can still be incorrect; use verified lessons and answer explanations.
- Existing local and Google progress, reminders, videos, Quiet Yellow UI, and free-tier AI configuration are retained. Tutor chat remains session-only. Existing exam history may have a different subject distribution; its weighted estimate is not directly comparable.

### Validation

Structural tests confirmed counts, answer indices, unique IDs, distinct mock prompts and five options per new mock item. Simulated in-page Chromium tests covered topic navigation, hints, assisted-answer storage, mastery and retention, card scheduling, five-choice mock answers, timer initialization, simulated saved-state restoration, weighted scoring, Markdown, math fallback and keyboard shortcuts. Real reload, OAuth, Firestore and Groq requests were not verified in this environment. Direct navigation was blocked; browser tests used injected test data and simulated endpoints.

The older setup guide below is retained for recovery and reference. Its original reminder and version descriptions may be superseded by the later sections and this release.

# CSE Mastery — Accounts & Study Reminders

This is a complete replacement package for the hosted CSE Mastery site. It retains the Quiet Yellow UI, local reviewer, video library, Groq AI, MathJax, and dialogs. Upload all files at the repository root, not the ZIP itself. Do not upload secrets or change existing Groq credentials. Export your browser progress before updating (Settings → Export progress). Keep the same Render URL.

## 1. Update the existing site

Extract the ZIP and upload all files to the root of the existing GitHub repository, replacing matching files. Commit changes. Render should deploy automatically; otherwise choose Manual Deploy → Deploy latest commit. Keep the existing build and start commands:

- Build: `pip install -r requirements.txt`
- Start: `gunicorn --workers 1 --threads 4 --timeout 90 --bind 0.0.0.0:$PORT app:application`

Keep `GROQ_API_KEY`, `SITE_PASSWORD` (16+ characters), `AI_DAILY_LIMIT=30`, optional `GROQ_MODEL` and `YOUTUBE_API_KEY` unchanged. `RENDER_EXTERNAL_URL` normally supplies the origin; if not, set `SITE_ORIGIN` to the exact HTTPS origin, no trailing slash. Stay on Render Free and Groq Free; do not enable paid billing. Without Firebase config the site remains in its existing private password mode and all the chat/reminder improvements work.

## 2. Free Google sign-in and cloud progress (optional activation)

1. Visit https://console.firebase.google.com/ and create a project. Decline Analytics if not needed. Keep the **Spark** no-cost plan; do not link a billing account or start a paid/trial upgrade. Firebase Authentication with Google and Firestore have free allowances; availability and quotas may change.
2. Project Overview → Add app → Web (`</>` icon), register a web app, e.g. CSE Mastery. Do not enable Firebase Hosting; Render already hosts the site. Copy the `firebaseConfig` values (not the `const firebaseConfig =` code). You will use JSON with quoted keys. Use default `authDomain`, typically `<projectId>.firebaseapp.com`.
3. Build → Authentication → Get started → Sign-in method → Google → Enable. Choose your support email and Save. Authentication → Settings → Authorized domains → Add your Render hostname, e.g. `cse-mastery.onrender.com` (no `https://`, no slash; use your actual hostname). Keep Firebase's default authorized domains. Use a normal browser, allow the sign-in popup.
4. Build → Firestore Database → Create database → Standard edition (if prompted) → select a supported location → Start in production mode. Do not enable billing. On Firestore's Rules tab replace all rules with the contents of `firestore.rules` from this package and Publish. These deny access to other users' progress, deny listing, and allow only the user's own progress document with sequential revisions. **Do this before enabling Firebase on Render.** Do not use test-mode/open rules.
5. Render → your existing service → Environment → Add environment variable `FIREBASE_CONFIG`. Paste the actual configuration as JSON on one line. Example (replace every example value with your own):

```json
{"apiKey":"YOUR_FIREBASE_WEB_API_KEY","authDomain":"YOUR_PROJECT_ID.firebaseapp.com","projectId":"YOUR_PROJECT_ID","appId":"YOUR_WEB_APP_ID","messagingSenderId":"YOUR_SENDER_ID","storageBucket":"YOUR_BUCKET"}
```

The four required keys are apiKey, authDomain, projectId and appId. The others are optional. This is the public web-app configuration, not an admin service-account key. **Never create or upload a service account private key.** Keep Groq and YouTube secret keys in Render only.

6. Optional: `AI_USER_DAILY_LIMIT=10` (default) per signed-in user, and `AI_ALLOWED_EMAILS` (comma-separated Google email addresses) to limit AI/video API access to selected people. Leave the latter unset if you want all signed-in Google users to access the AI. The shared `AI_DAILY_LIMIT=30` default applies across all students, not per account. Requests are also throttled and there is no paid fallback. In-memory app rate counters reset on server restart; provider quotas are the final safety limit. Free services may sleep or throttle.
7. Save and redeploy. Open the Render URL, then Settings → Account → Continue with Google. **Once Firebase is configured the written reviewer is open to guests; the old shared HTTP Basic password gate is removed.** AI and optional YouTube search require a verified Google account (and any configured allowlist). The backend verifies signed Firebase ID tokens. Guests use local storage and offline tutor notes. You may remove SITE_PASSWORD later if desired; keeping it is harmless.
8. Test: sign in using your own Google account, answer a practice item, wait for the “Progress synced” status in Settings, then use a different browser to sign into the same account. Verify progress is restored. Sign out and test a different Google account (no shared progress). Try the AI tutor after signing in. A separate browser guest should not be able to call the AI endpoint. If the popup fails, check Authorized domains, Google provider, browser pop-up settings and Render logs. If progress doesn't sync, check the Firestore database/rules, then click Sync now. Do not share secrets in screenshots.

## 3. Account behavior

- Old guest progress remains in the same browser. On first login to a new empty account, choose Copy progress if prompted. If you skip that step, you can export guest progress, sign in, and import it into the account (replaces the current account snapshot after confirmation). Signed-in accounts have separate browser caches and one private Firestore document. Quiz history, completed lessons, bookmarks, flashcards, saved videos/notes, preferences and active sessions are included. Tutor conversations are session-only and not synced.
- Progress auto-saves to the device and syncs after a short delay. In Settings, use Sync now to fetch or upload progress. Close one device before studying on another, or sync before switching. Concurrent edits are not automatically merged; if the remote revision changes while local changes are pending, sync pauses and asks you to choose which copy to keep. Export a backup before resolving. Unsent local changes remain on that device. There is a size limit of 850 KB for the cloud snapshot; large progress histories can still be exported locally. Use a personal browser or clear site data after signing out on shared devices if you do not want local caches retained.
- Reset all progress is destructive and can sync the reset to the account. No silent automatic replacement on sync conflict.
- Chat sends with Enter; Shift+Enter creates a new line. The Send button remains available on touchscreens. Messages animate only when newly appended. Thinking animation and scrolling respect reduced-motion settings. MathJax and safe Markdown are preserved. Animation is not token streaming; the whole AI response arrives before being animated.

## 4. Reminders

Settings → Study reminders → Remind me while studying (opt-in). Daily times in Asia/Manila: 9:00 AM, 12:00 PM, 3:00 PM, 5:30 PM, 8:00 PM. The site shows a centered reminder within five minutes of each time when an active tab is visible, with no interruption during exams or while a dialog is open. Missed slots are skipped, not queued. They stop after the selected exam date. The website cannot reliably notify when closed or asleep. For reminders outside the website, use Add schedule to calendar to download the recurring .ics file (five events, with alarms, through the selected exam date). Import it once into your chosen calendar (Google Calendar on desktop: Settings → Import & export → Import), and verify notification settings on each device. Calendar clients differ in importing alarm settings; manually enable notifications on the five series if necessary. Remove old series before importing a replacement schedule to prevent duplicates.

## 5. Developer notes and validation

Firebase Web SDK v12.5.0 is fetched from Google's CDN when accounts are enabled; no Firebase code runs in legacy mode beyond the config check. `firestore.rules` must be published manually. Server token verification uses google-auth with the configured Firebase project audience, issuer and Google sign-in provider; Google ID tokens are not accepted in place of Firebase ID tokens. All secret API requests remain server-side. Account data is sent to Firestore; chat requests are separately sent to Groq as before. Hosting uses existing free plans; Firebase Spark has quotas, and shared free AI availability cannot be guaranteed for many users.

Browser tests use simulated Firebase/Groq because live accounts and direct navigation are unavailable in the test environment. Actual OAuth sign-in, Firestore security rule deployment, actual cloud sync between devices and live Groq calls require owner verification. The calendar reminder file is generated client-side, not a background web push service. No account or notification service has been created on your behalf.

References: https://firebase.google.com/docs/auth/web/google-signin · https://firebase.google.com/docs/projects/billing/firebase-pricing-plans · https://firebase.google.com/docs/auth/admin/verify-id-tokens

## 6. Chat workspace and flexible reminders update

Upload the updated index.html and accounts.js (template.html is included for future builds). Your existing Firebase and Groq configuration and Firestore rules remain unchanged. The website icon is embedded in the HTML. The tutor uses a fixed viewport layout with a scrollable conversation, persistent composer, side-entry animation and a jump-to-latest button. Mouse wheel easing is optional via Comfort settings; touch and small trackpad scrolls remain native. Welcome intro appears once per browser.

Settings → Study reminders: Automatic uses 9 AM, noon, 3 PM, 5:30 PM and 8 PM, or choose five distinct custom times within that range and save. Preferences sync with the account. Enable website reminders separately. Calendar exports reflect saved times.

Optional Gmail email: choose Set up Gmail reminders to download a .gs script with your saved schedule. In https://script.google.com/ create a new personal project, paste the downloaded text into Code.gs, save, select installCseReminders, and Run. Review and authorize only the permissions needed. The script sends to the installing account, up to five emails daily, stops after the selected exam date, and uses a five-minute timer with a 15-minute delivery window (delivery timing is approximate, not guaranteed). To stop, run stopCseReminders or delete the trigger in Apps Script. To change schedule, replace the code in the same project and run installCseReminders again. This uses consumer Apps Script quotas and does not depend on Render being awake. No email is sent until you install the script. Google Chat direct messages are not integrated; Google Workspace webhooks require eligible Workspace accounts and admin permissions. No Gmail credentials or email-sending secrets are stored in CSE Mastery.
