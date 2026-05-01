# Email Cleaner

Trash insignificant Gmail emails (no attachments) from 10 common noise categories.

## Categories

| # | Category | What it targets |
|---|----------|----------------|
| 1 | 🛍️ Promotions & Marketing | Gmail Promotions tab, sales blasts |
| 2 | 📰 Newsletters & Digests | Unsubscribe-footer emails, digests |
| 3 | 📱 Social Media Notifications | Facebook, Instagram, LinkedIn, Twitter/X, TikTok, Reddit, YouTube |
| 4 | 📦 Order & Shipping Updates | Order confirmations, tracking, delivery notices |
| 5 | 🔔 App & Service Notifications | GitHub, Jira, Slack, Notion, Trello, Asana |
| 6 | 🏷️ Deals, Coupons & Offers | Discount codes, flash sales, promo codes |
| 7 | 🔐 Account & Security Alerts | Login notices, password resets, verify-email messages |
| 8 | 📋 Survey & Feedback Requests | NPS surveys, post-purchase feedback |
| 9 | 🤖 Automated System Emails | noreply / do-not-reply senders |
| 10 | 📅 Event & Webinar Invites | Webinar registrations, virtual event invites |

All categories **exclude emails with attachments** — if a message has a file attached, it's left alone.

Emails are moved to **Trash** (not permanently deleted), so you can restore anything if needed.

---

## Setup

### 1. Install dependencies

```bash
pip install -r requirements.txt
```

### 2. Create Google Cloud credentials

1. Go to [Google Cloud Console](https://console.cloud.google.com/).
2. Create a new project (or select an existing one).
3. Enable the **Gmail API**:
   - APIs & Services → Enable APIs → search "Gmail API" → Enable.
4. Create credentials:
   - APIs & Services → Credentials → Create Credentials → **OAuth 2.0 Client ID**.
   - Application type: **Desktop app**.
   - Download the JSON file and save it as **`credentials.json`** in this folder.
5. Add your Gmail address as a **Test user**:
   - APIs & Services → OAuth consent screen → Test users → Add Users.

### 3. Run

```bash
python main.py
```

A browser window will open for the one-time OAuth login. After that, a `token.json` is saved so future runs skip the browser step.

---

## How it works

1. **Scan** — queries Gmail for each category using Gmail search operators, filtering out any email that has an attachment (`-has:attachment`).
2. **Preview** — shows a table with match counts per category. Nothing is changed yet.
3. **Select** — choose individual categories or accept all.
4. **Trash** — moves matched emails to Trash using Gmail's `batchModify` API (up to 1000 per call).
