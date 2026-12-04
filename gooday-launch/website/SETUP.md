# Gooday waitlist site: setup steps

Two landing pages on one domain, for the Meta ad test:

- `https://trygooday.com/collagen/` (angle A, peach collagen)
- `https://trygooday.com/superfood/` (angle B, green apple fibre and greens)
- `https://trygooday.com/` goes to /superfood/
- `https://trygooday.com/privacy/` privacy policy (linked in each page's footer; Meta wants one for lead ads)

Everything is plain HTML in the `gooday-site` folder (or unzip gooday-site.zip). No build step. Total size is about 100 KB, so the free hosting tier covers it easily.

## 1. Buy the domain (about A$17 a year)

Recommended: **trygooday.com**. Backups: hellogooday.com, eatgooday.com, goodayjelly.com.
(Checked free on 4 Dec 2026 in the .com registry. gooday.com, gooday.com.au and getgooday.com are taken.)

1. Go to porkbun.com (or Cloudflare Registrar). Both charge about US$11 a year at cost, with no first-year trick. A .com needs no ABN.
2. Search trygooday.com and buy 1 year. Keep WHOIS privacy on (free). Turn auto-renew on.
3. Use the Gooday email (goodaysportsjelly@gmail.com) for the account, with two-factor sign-in.

## 2. Put the site on Netlify (free)

1. Sign up at app.netlify.com with the Gooday email.
2. Add new project > Deploy manually. Drag the whole `gooday-site` folder (the one with index.html, collagen/, superfood/, assets/) onto the page.
3. Turn on forms: Project configuration > Forms > Enable form detection. Then deploy again (drag the folder once more) so Netlify finds the two waitlist forms.
4. Check the free netlify.app address it gives you: both pages load, and a test email on each page shows up under Forms as `waitlist-collagen` or `waitlist-superfood`.
5. Optional: Forms > Form notifications > add an email notification so each signup emails you.

Free plan facts (Netlify, Dec 2026): 300 credits a month, form submissions are free and unlimited, a deploy costs 15 credits, and bandwidth costs 20 credits a GB. A page view here is about 0.1 MB, so that's tens of thousands of visits a month. If credits run out the site pauses until next month, so check Usage weekly during the test.

## 3. Connect the domain

1. In Netlify: Domain management > Add a domain > trygooday.com. Choose **Netlify DNS** when asked.
2. Netlify shows four nameservers (like dns1.p0X.nsone.net). In Porkbun: Domain > Authoritative nameservers > replace with Netlify's four.
3. Wait (usually under an hour, up to 24). Netlify then issues the HTTPS certificate on its own. Set trygooday.com as the primary domain so www redirects to it.

## 4. Meta pixel

1. In Meta Events Manager: Connect data sources > Web > Meta Pixel. Name it "Gooday website". Copy the pixel ID (a long number).
2. In `collagen/index.html` and `superfood/index.html`, replace `YOUR_PIXEL_ID` with that number (it appears twice in each file, four times in total). Redeploy.
   (Or send the ID to Justin and Claude will fill it in.)
3. The pages already fire `PageView` on load and `Lead` when someone joins the waitlist. Check with the Meta Pixel Helper Chrome extension, or Events Manager > Test events.

## 5. Meta domain verification

1. Business Settings > Brand safety > Domains > Add > trygooday.com.
2. Choose **DNS TXT record**. Copy the value (`facebook-domain-verification=...`).
3. In Netlify: Domain management > trygooday.com > Netlify DNS > Add new record > TXT, name `@`, value as copied.
4. Back in Meta, click Verify (can take up to 72 hours, usually minutes).
   (If you prefer the meta-tag method, paste Meta's tag into `index.html` where the comment says, and redeploy.)
5. Events Manager > the pixel > Aggregated Event Measurement: make `Lead` the top event.

## 6. Ad links

Use these as the ad destination URLs:

- Collagen ads: `https://trygooday.com/collagen/?utm_source=meta&utm_campaign=waitlist_test&utm_content={{ad.name}}`
- Superfood ads: `https://trygooday.com/superfood/?utm_source=meta&utm_campaign=waitlist_test&utm_content={{ad.name}}`

The UTM values are saved with each signup, so you can see which ad brought which email (Forms > export CSV).

## Changing the pages later

Edit the HTML, then drag the folder onto Netlify > Deploys again. Each deploy costs 15 credits, so batch edits.
