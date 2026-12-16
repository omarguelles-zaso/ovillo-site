# Ovillo website

Plain static site: `index.html`, `support.html`, `privacy.html`, `404.html`, `style.css`, the logo pictures and `fonts/`.
No build step, no scripts, no cookies, nothing loaded from other sites (the Poppins font is served from this site; its licence is in `fonts/`).

## Change the name
Replace the word `Ovillo` in the HTML files (one search-and-replace across the folder).

## Change the logo
The logo is the app's own mark, taken from the Mac app icon.
- `logo-mark.png`: the header mark on light backgrounds (navy and gold)
- `logo-mark-dark.png`: the same mark for dark mode (cream and gold)
- `favicon.png` and `apple-touch-icon.png`: the app icon, for browser tabs and phones
To change it, replace these four files with new ones of the same names.

## Colours
All colours are at the top of `style.css`: navy #13294B, gold #E0A526, cream #F6EFE2, the app's own.

## App Store Connect
- Support URL: https://ovillo.team/support
- Privacy Policy URL: https://ovillo.team/privacy

## Before publishing the privacy page
Every line in the privacy table must match what the app actually does. If the app ever contacts something when it opens (for example web fonts), add it to the table first.

## Hosting (Cloudflare Pages)
Workers & Pages → Create → Pages → Upload assets → drag this folder → then add the custom domain `ovillo.team`.
Email: Cloudflare Email Routing can forward support@ovillo.team to your own inbox, for free.
