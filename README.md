# ATLAS AI — Starter

A mobile-friendly Streamlit starter dashboard for an educational trading research assistant.

## What this starter includes
- Bengali / English interface toggle
- Home dashboard
- AI Chat placeholder
- Market Watch placeholder (no fabricated prices)
- Paper-trading journal interface
- No broker connection and no real order execution

## Deploy from an Android phone
1. Create or sign in to a GitHub account in your mobile browser.
2. Create a new **public** repository named `atlas-ai`.
3. Upload `app.py` and `requirements.txt` from this folder.
4. Open Streamlit Community Cloud and sign in with GitHub.
5. Choose **New app**, select the `atlas-ai` repository, and set the main file to `app.py`.
6. Deploy. Streamlit will provide a web-app address that can be added to your Android home screen.

## Important
This is only a starter interface. It does not yet contain an AI model, live market feed, persistent database, or Telegram integration. Add those one at a time after the app is deployed. Keep API keys private and store them in the hosting provider's Secrets settings, never in `app.py` or a public repository.

Use this project for learning and simulated paper trading only. Market data may be delayed or unavailable, and no trading result is guaranteed.
