# CSE Mastery — Free Hosted Edition

Personal Quiet Yellow CSE Professional reviewer, 24 lessons and 1,058 questions, video library, and real AI tutor via Groq. No paid fallback is configured. Keep both accounts on their free plans and do not add a payment method. Free quotas and availability may change. Educational material is unchanged and is not independently fact-checked or CSC-accredited.

## Setup (no code editing)
1. Extract this ZIP. Create a private GitHub repository at https://github.com/new and upload the extracted files to its root. Do not upload secrets.
2. Sign into https://console.groq.com/keys and create a key on the Free plan. Do not upgrade or enable billing. Verify model access and limits at https://console.groq.com/settings/limits (or the Limits tab in your console). The fixed model is openai/gpt-oss-120b.
3. Open https://dashboard.render.com/ and choose New > Web Service. Connect your private repo. Select Python runtime and Free instance. Use build command `pip install -r requirements.txt` and start command `gunicorn --workers 1 --threads 4 --timeout 90 --bind 0.0.0.0:$PORT app:application`. Health check path: `/health`. Alternatively use the included render.yaml Blueprint if the dashboard supports it. Do not add a card, paid disk, paid database, or paid workspace plan. If account verification requires payment details, stop rather than enable billing.
4. Set environment variables in Render (not GitHub): SITE_PASSWORD = unique random password of at least 16 characters; GROQ_API_KEY = your private free key; AI_DAILY_LIMIT = 30. Optional YOUTUBE_API_KEY = a key restricted to YouTube Data API v3; keep its project on no-billing usage. Video search links work without it. Render supplies RENDER_EXTERNAL_URL; if needed set SITE_ORIGIN to the exact HTTPS origin without a trailing slash.
5. Deploy. Open the free onrender.com HTTPS address. Login username: student; password: your SITE_PASSWORD. Open AI tutor and send a test question. A configured status alone is not a successful API call. Do not share your API key or password.
6. Export progress from the previous offline website and import into the hosted app. Browser storage is per device/origin; no cloud sync. Export backups regularly.

## Free limits and privacy
- Render Free has 750 instance hours per workspace/month, sleeps after 15 idle minutes and may take around a minute to restart. Free services may be suspended if quotas run out when no payment method is attached. See https://render.com/docs/free.
- Groq free limits vary by account and may change. As checked 2026-12-15, the public table lists 100 requests/day, 10/minute, 8K tokens/minute and 200K tokens/day for GPT-OSS 120B. See https://console.groq.com/docs/rate-limits. The app defaults to 30 requests per rolling 24 hours, one concurrent request, at least 7 seconds between calls. Local counters reset on restart; provider quota is authoritative. No automatic upgrade or fallback to a paid endpoint. Keep your accounts on Free.
- The tutor sends recent chat, selected reviewer content and aggregate practice scores to Groq. Do not enter private personal details. AI can make errors; verify facts and calculations. If quota runs out, use built-in lessons and practice. The separate offline HTML can be used independently.
- Password protection uses HTTPS Basic authentication intended for one person; no external security audit. Browser credential caching varies. Close the private browser session to sign out. API keys stay server-side; API POSTs require exact same origin. Never expose secrets in HTML or repository.
- Facebook public embeds depend on permissions; video discovery uses search links unless optional YouTube API is configured.

## Optional local test
Use Python 3.10+ on Linux/macOS or WSL. Install requirements, set SITE_PASSWORD, SITE_ORIGIN=http://127.0.0.1:8765 and optional GROQ_API_KEY; run `gunicorn --workers 1 --threads 4 --bind 127.0.0.1:8765 app:application`.
