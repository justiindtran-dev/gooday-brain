# Gooday waitlist site: setup steps

Two landing pages on one domain, for the Meta ad test:

- `https://trygooday.com/fibre/` Fibre + Greens Jelly (green grape by default, with a "which flavour first?" vote: green grape, peach, green apple)
- `https://trygooday.com/night/` Gooday Night, the grape evening jelly
- `https://trygooday.com/collagen/` the older collagen page, kept as is
- `https://trygooday.com/` goes to /fibre/, and the old /superfood/ link redirects to /fibre/
- `https://trygooday.com/privacy/` privacy policy (linked in each page's footer; Meta wants one for lead ads)

Everything is plain HTML in the `gooday-site` folder (or unzip gooday-site.zip). No build step. Total size is about 300 KB, so the free hosting tier covers it easily.

## 1. Buy the domain (about A$17 a year)

Recommended: **trygooday.com**. Backups: hellogooday.com, eatgooday.com, goodayjelly.com.
(Checked free on 4 Dec 2026 in the .com registry. gooday.com, gooday.com.au and getgooday.com are taken.)

1. Go to porkbun.com (or Cloudflare Registrar). Both charge about US$11 a year at cost, with no first-year trick. A .com needs no ABN.
2. Search trygooday.com and buy 1 year. Keep WHOIS privacy on (free). Turn auto-renew on.
3. Use the Gooday email (goodaysportsjelly@gmail.com) for the account, with two-factor sign-in.

## 2. Put the site on Netlify (free)

1. Sign up at app.netlify.com with the Gooday email.
2. Add new project > Deploy manually. Drag the whole `gooday-site` folder (the one with index.html, collagen/, superfood/, assets/) onto the page.
3. Turn on forms: Project configuration > Forms > Enable form detection. Then deploy again (drag the folder once more) so Netlify finds the waitlist forms.
4. Check the free netlify.app address it gives you: both pages load, and a test email on each page shows up under Forms as `waitlist-fibre`, `waitlist-night` or `waitlist-collagen`.
5. Optional: Forms > Form notifications > add an email notification so each signup emails you.

Free plan facts (Netlify, Dec 2026): 300 credits a month, form submissions are free and unlimited, a deploy costs 15 credits, and bandwidth costs 20 credits a GB. A page view here is about 0.1 MB, so that's tens of thousands of visits a month. If credits run out the site pauses until next month, so check Usage weekly during the test.

## 3. Connect the domain

1. In Netlify: Domain management > Add a domain > trygooday.com. Choose **Netlify DNS** when asked.
2. Netlify shows four nameservers (like dns1.p0X.nsone.net). In Porkbun: Domain > Authoritative nameservers > replace with Netlify's four.
3. Wait (usually under an hour, up to 24). Netlify then issues the HTTPS certificate on its own. Set trygooday.com as the primary domain so www redirects to it.

## 4. Meta pixel

1. In Meta Events Manager: Connect data sources > Web > Meta Pixel. Name it "Gooday website". Copy the pixel ID (a long number).
2. In `fibre/index.html`, `night/index.html` and `collagen/index.html`, replace `YOUR_PIXEL_ID` with that number (twice in each file). Redeploy.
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

Each page swaps its headline to match the ad, so the click lands on the same words the person just read. Use these destination URLs:

| Ad | Destination URL |
|---|---|
| No mixing. No shaker. Just squeeze. (green grape) | `https://trygooday.com/fibre/?ad=mixing&utm_source=meta&utm_campaign=waitlist_test&utm_content={{ad.name}}` |
| A little treat. A daily habit. (green grape) | `https://trygooday.com/fibre/?ad=treat&utm_source=meta&utm_campaign=waitlist_test&utm_content={{ad.name}}` |
| Goodness to go. (green grape) | `https://trygooday.com/fibre/?ad=go&utm_source=meta&utm_campaign=waitlist_test&utm_content={{ad.name}}` |
| Goodness to go. (peach) | `https://trygooday.com/fibre/?ad=go&flavour=peach&utm_source=meta&utm_campaign=waitlist_test&utm_content={{ad.name}}` |
| Good habits taste better. (night) | `https://trygooday.com/night/?ad=habits&utm_source=meta&utm_campaign=waitlist_test&utm_content={{ad.name}}` |
| Wind down with Gooday. (night) | `https://trygooday.com/night/?ad=winddown&utm_source=meta&utm_campaign=waitlist_test&utm_content={{ad.name}}` |

Each signup saves the email, the flavour vote, the ad headline and the UTM tags (Forms > export CSV). The pixel's Lead event carries the page and flavour too.

## Changing the pages later

The two main pages are generated by `source/build.py` (run `python3 build.py gooday-site`), or edit the HTML directly. Then drag the folder onto Netlify > Deploys again. Each deploy costs 15 credits, so batch edits.
