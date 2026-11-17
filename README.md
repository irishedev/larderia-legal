# larderia-legal

Public legal pages for [Larderia](https://github.com/irishedev/inventory-app) (privacy policy, how to delete your data). Larderia is local-only: there are no accounts.

Hosted on **GitHub Pages** so the app repo can stay private.

## Live URLs

Canonical English (use in App Store Connect / Google Play Console):

- **Privacy:** https://irishedev.github.io/larderia-legal/privacy.html
- **Delete your data:** https://irishedev.github.io/larderia-legal/delete-data.html

The old `delete-account*.html` URLs redirect to the matching `delete-data*.html` page, so links in store consoles and older app versions keep working.

Localized pages (linked from the in-app Settings footer by device/app language):

| Locale | Privacy | Delete your data |
|--------|---------|------------------|
| English | `privacy.html` | `delete-data.html` |
| Deutsch | `privacy-de.html` | `delete-data-de.html` |
| Español | `privacy-es.html` | `delete-data-es.html` |
| Français | `privacy-fr.html` | `delete-data-fr.html` |
| 日本語 | `privacy-ja.html` | `delete-data-ja.html` |
| 한국어 | `privacy-ko.html` | `delete-data-ko.html` |
| Português | `privacy-pt.html` | `delete-data-pt.html` |
| 简体中文 | `privacy-zh.html` | `delete-data-zh.html` |
| 繁體中文 | `privacy-zh-Hant.html` | `delete-data-zh-Hant.html` |

Each page includes a language switcher linking all versions.

## Updating content

1. Edit `legal_content.py` (the source for every page and language). Change all nine languages together, and do not edit the generated HTML by hand.
2. Regenerate HTML:

   ```bash
   python3 generate_pages.py
   ```

3. Commit and push. No app release is required unless URL paths change.

All nine languages were regenerated from `legal_content.py` on **2026-11-17** for the
local-only app (no accounts, no Firebase).

The app resolves locale-specific URLs in `inventory-app/lib/core/constants/app_urls.dart`.

## One-time setup

1. Create a **public** repo named `larderia-legal` on GitHub (under `irishedev`).
2. Push this folder.
3. In the repo: **Settings → Pages →** source **Deploy from branch** → branch `main`, folder **`/ (root)`** → Save.
4. Wait 1–2 minutes and open the live URL in a private browser window.
