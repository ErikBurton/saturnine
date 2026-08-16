# Saturnine — band website

One-page site for Saturnine (Herriman, UT). Static HTML/CSS/JS, hosted on
GitHub Pages, fan signup writes to a Google Sheet.

```
saturnine-website/
├── index.html
├── css/style.css
├── js/main.js
├── images/              # optimized photos (see process_images.py)
├── process_images.py    # Python/Pillow script used to resize the source photos
├── apps-script/Code.gs  # Google Apps Script — receives signups, writes to the Sheet
├── CNAME                # custom domain for GitHub Pages
└── README.md
```

## 1. Preview it locally

No build step — it's plain HTML/CSS/JS. From this folder:

```bash
python3 -m http.server 8000
```

Then open `http://localhost:8000`.

## 2. Push to GitHub Pages (your account, ErikBurton)

```bash
cd ~/Desktop/Websites
mkdir saturnine-website && cd saturnine-website
# copy all the files from this project in here

git init
git add .
git commit -m "Initial Saturnine site"
git branch -M main
git remote add origin https://github.com/ErikBurton/saturnine-website.git
git push -u origin main
```

Then on GitHub: **Settings → Pages → Source: `main` branch, `/ (root)`**.
It'll be live at `https://erikburton.github.io/saturnine-website/` within a
minute or two.

## 3. Point saturnine.com at it

The repo already has a `CNAME` file with `saturnine.com` in it, so once the
domain's DNS is pointed at GitHub Pages it'll serve on the custom domain
automatically — same pattern as `standarddeviationband.com`.

**You'll need to actually own `saturnine.com` first** — check availability
and register it (Namecheap, same as before) if you haven't already.

At your registrar, set:

| Type  | Host | Value                  |
|-------|------|-------------------------|
| A     | @    | 185.199.108.153         |
| A     | @    | 185.199.109.153         |
| A     | @    | 185.199.110.153         |
| A     | @    | 185.199.111.153         |
| CNAME | www  | erikburton.github.io    |

Then in the repo's **Settings → Pages**, enter `saturnine.com` as the custom
domain and check **Enforce HTTPS** once it's verified (can take up to a
couple hours for DNS to propagate).

## 4. Fan signup / Google Sheet setup

The signup form posts to a Google Apps Script Web App, which appends each
signup as a row in a Sheet. No backend server needed.

1. Create a new Google Sheet. Add a header row: `Name | Email | Submitted At`
2. In the Sheet, go to **Extensions → Apps Script**.
3. Delete the placeholder code and paste in the contents of
   `apps-script/Code.gs` from this project.
4. Click **Deploy → New deployment**, select type **Web app**.
   - Execute as: **Me**
   - Who has access: **Anyone**
5. Click Deploy, authorize it, and copy the **Web app URL** it gives you.
6. Open `js/main.js` and replace `PASTE_YOUR_APPS_SCRIPT_WEB_APP_URL_HERE`
   with that URL.
7. Commit and push — signups will now land as rows in your Sheet.

If you ever need to redeploy the script after editing it, use
**Deploy → Manage deployments → Edit → New version**, otherwise the live
URL keeps serving the old code.

## 5. Swapping photos or copy later

- Source photos live outside this repo; `process_images.py` resizes/compresses
  whatever's in `/mnt/user-data/uploads` (or wherever you point `SRC_DIR`) into
  `images/`. Update the `SOURCES` list and rerun it with new shots.
- Bio copy, tagline, and social links are plain text in `index.html` — the
  Instagram/Facebook links in the footer are placeholders, swap in the real
  handles.

## Notes on the design

Blackletter wordmark matches the hand-painted logo on the kick drum. Palette
is newsprint paper + near-black with a splatter-pink accent pulled from the
confetti drumhead, plus a dull brass used for the "Saturn" association in the
name. The signup section is styled like a street-post flyer with a tear-tab
fringe along the bottom — a nod to how DIY/punk shows actually get promoted.
