# Productivity Planner

A private planner for tasks, projects, goals, habits, finances, wellbeing, notes, journal and a vision board. There is no account and no database: everything a customer enters is saved in the browser on their own device.

## Screenshots

These use the example workspace that comes with the app.

![Overview on a computer](screenshots/overview.jpg)

| Goals | Habits |
| --- | --- |
| ![Goals with colour cards](screenshots/goals.jpg) | ![Habit tracker](screenshots/habits.jpg) |
| **Finances** | **Notes in dark mode** |
| ![Finances overview](screenshots/finances.jpg) | ![Notes in dark mode](screenshots/notes-dark.jpg) |

On a phone:

<p>
  <img src="screenshots/phone-overview.jpg" alt="Overview on a phone" width="250">
  <img src="screenshots/phone-planner.jpg" alt="Daily planner on a phone" width="250">
  <img src="screenshots/phone-habits.jpg" alt="Habit tracker on a phone" width="250">
</p>

## Files

| File | What it does |
| --- | --- |
| `index.html` | The whole app. The same file is the Etsy download and the web app. |
| `sw.js` | Offline support for the web app. |
| `manifest.webmanifest` | App name, colours and icons, used when someone installs the web app. |
| `icons/` | Icons for the home screen, Dock and Start menu. |
| `tools/` | Makes the free demo from this app (see Releasing an update). Customers never use these files. |
| `screenshots/` | Pictures for this page. The app never loads them. |
| `wrangler.jsonc` | Cloudflare hosting settings. |
| `.assetsignore` | Files Cloudflare doesn't publish: `tools/`, `screenshots/` and this page. |

## Two ways to use it

1. **Downloaded file.** Customers open `index.html` in Chrome, Edge, Firefox or Safari. It works offline. Offline support and the install option stay switched off in this mode, so the file behaves exactly as before.
2. **Web app (PWA).** Host this folder on a website with HTTPS. Customers open the link once while online. After that it opens offline too, and they can install it:
   - Chrome or Edge (Windows, Mac, Android): the **Install app** button in Settings → About & help, or the install icon in the address bar.
   - iPhone or iPad: Safari → Share → **Add to Home Screen**.
   - Mac Safari: File → **Add to Dock**.

## Hosting

Use a host that allows commercial use on its free plan:

- **Cloudflare** (recommended; works with a private repository). This repository includes `wrangler.jsonc`, so there are no build settings to fill in. In the Cloudflare dashboard go to **Workers & Pages** → **Create application** → **GitHub**, pick this repository, keep the project name `productivity-standalone` and select **Save and Deploy**. Every push to the default branch (`pwa-launch`) updates the live app, and other branches get a preview link. If you choose a different project name, change `name` in `wrangler.jsonc` to match, or the builds fail.
- **Netlify** also allows commercial projects on its free plan. It needs no build command; publish the repository folder.

Don't use GitHub Pages or Vercel's Hobby plan for this. Their terms don't allow commercial use.

**Choose the final web address before launch.** Each customer's data belongs to the web address they used. If the address changes later, customers have to move their data with Back up JSON and Restore backup.

## Releasing an update

1. Replace `index.html` and keep the file name. Customers get the new version the next time they open the app while online. Offline, they keep using the last version they opened.
2. If you change the icons or `manifest.webmanifest`, also change `VERSION` at the top of `sw.js` (for example `v1.4.1`) so installed copies download the new files.
3. Upload the new `index.html` to the Etsy listing for customers who use the downloaded file.
4. Update the free demo in [productivity-app](https://github.com/aipoweredsolutions/productivity-app). With both repositories in the same folder, run `python3 tools/make-demo.py ../productivity-app/index.html` here, then commit and push `index.html` in productivity-app.

## Customer data

- Data is stored in the browser on each device. Nothing is sent to the web host; it only serves the app files.
- Each browser, the downloaded file and the web app keep separate data. On iPhone, iPad and Mac, the Home Screen or Dock app is also separate from Safari. Customers move data with **Back up JSON** and **Restore backup** (Settings → Data & backups).
- On iPhone, iPad and Mac Safari, the browser can erase a website's data if it isn't opened for about a week. The Home Screen or Dock app isn't affected, so the web app shows Apple users a notice asking them to install it.
- Settings → Data & backups → Sync between devices keeps one file in a cloud folder the customer already uses (Google Drive, Dropbox, OneDrive or iCloud Drive). No account or database is involved.

## Before launch

- Try it on real devices: Windows (Chrome and Edge), Mac (Safari and Chrome), iPhone (Safari, then Add to Home Screen) and Android (Chrome, then install).
- Set up sync with a real cloud folder on two devices and make a change on each.
- Open the web app once, turn on airplane mode, close it and open it again.
- Back up, clear the workspace, then restore the backup.

## License

For personal use only. No redistribution, resale, or repackaging.
