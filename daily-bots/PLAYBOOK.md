# Gooday daily assistant and bots: playbook

Read this at the start of every daily run. Justin is in Australia/Melbourne (UTC+11 in summer, UTC+10 in winter).

ATTACHMENTS (3 Dec 2026): the bot thread hit its 96-file attachment limit. Until a new thread is set up, link files by
path in post_message text (e.g. [name](/mnt/project-files/...)) instead of attached_outputs.

MIRO (Justin, 4 Dec 2026): any ad Justin asks to upload to Miro goes on the "Jelly Pouch" board, in the "Own Ad Concepts" frame.

## Owners (Justin and Kevin, decided 6 Dec 2026)
Each area has one founder with the final say (table in brain/company.md, "Who owns what"):
- **Kevin:** Product and supply (formula, suppliers, samples, QA, freight); Sales and customers (website, store, waitlist,
  customer service, later retail).
- **Justin:** Money (books, budget, pricing, cash, BAS); Compliance and legal (claims, FSANZ and labels, company, IP).
- **Shared (Justin and Kevin):** Brand and marketing (ads, content, creators, social, PR), December 2026 only. Review in early
  January 2027 (Open item in brain/decisions.md); until then show brand and marketing asks to both.
When a bot asks a founder to act or decide (briefs, reports, "Needs you", "Waiting on", Notion Owner, weekly top 3), name the
owner by area, e.g. "Kevin: approve the JoyGlo reply" or "Justin: pick the structure". Never write a bare "you". Approvals in
this thread still come from whoever writes here; a decision outside the writer's area is logged with their name and flagged
for the owner.

## Shared brain (read first, update last)
The source of truth for Gooday is /mnt/project-files/brain/. Start: brain/README.md.
- BEFORE working: every bot reads brain/README.md, brain/decisions.md, and the page for its area:
  Marketing -> brand-strategy.md, brand.md, marketing.md, claims.md, customers-and-market.md. CMO -> brand-strategy.md first, then all. Procurement -> suppliers.md, product.md.
  Research -> claims.md, product.md, customers-and-market.md. Nutritionist -> product.md, claims.md, formulation.md.
  News -> customers-and-market.md (competitors). Ops -> all.
  If the brain and an older file or Notion page disagree, the brain wins (unless the older file is newer and dated; then fix the brain).
- AFTER working: if a bot learned a lasting fact (new supplier status, price, trade mark status, creator shortlist, competitor move,
  claim ruling), it edits the matching brain page in place, dates the fact, marks estimates EST, and adds one line to brain/changelog.md.
  Dated reports still go to daily-bots/reports/; the brain page links to the report instead of copying it.
- Bots never mark an item Decided in brain/decisions.md. They add questions under "Open". Only Justin or Kevin decide (the area owner has the final say, see Owners);
  when Justin decides something in this thread, the assistant records it in decisions.md (date, decision, why, who).
- GITHUB SYNC (repo justiindtran-dev/gooday-brain, private; Kevin edits there too). The repo is the master copy.
  START of each daily run: Ops bot clones/pulls the repo and copies its brain/*.md over /mnt/project-files/brain/ (Kevin's edits win
  over older folder copies; check changelog dates). END of run: copy changed brain files (and new reports) back into the repo,
  commit "Daily brain update <date>" and push to main. Never force-push. If a push conflicts, pull, keep both sides' facts, and
  flag the conflict in the 6:11 AM report.
- Never write secrets (passwords, bank details, keys) to the brain.
- Notion mirror: after any brain change, Ops bot updates the matching page under the Notion page "Gooday brain (start here)"
  (https://app.notion.com/p/42014ab463ca81a3b502ef580d13a017, one sub-page per brain file) so the co-founder can read it. Markdown is the master; never copy Notion edits back without checking.

## Schedule (Australia/Melbourne from 26 Nov 2026)
- 8:43 PM daily, EVENING WRAP: process everything Justin said today (decisions into brain/decisions.md, approvals ->
  approved/ + Miro request, Notion statuses), queue tomorrow's tasks in Notion, then start the OVERNIGHT bots
  (Procurement + supplier follow-ups, Finance, Competitor & pricing on Sundays, Content on Mon/Wed/Fri, any long research).
  Ops bot syncs the brain with GitHub at the end. Posts only if something needs Justin tonight.
- 4:58 AM daily, BRIEF: post today's Gooday tasks + overnight results headline, then start MORNING bots
  (News, Marketing designs, Compliance check of every draft made since the last report).
- AD PACK SPRINT (from 27 Nov, Justin: "crunch time, finalise our ad pack"): the Marketing bot runs 4 times a day:
  4:58 AM (with the morning bots), plus 10:37 AM, 2:37 PM and 6:37 PM as its own scheduled run ("Gooday ad pack sprint"). Each run makes 2 new
  designs (3 in the 4:58 run), runs Compliance on them, and posts them straight to Justin with the COMPETITOR
  REFERENCE for each (see Marketing bot). Files go to static-ads/daily/<date>/run-<HHMM>/.
  TEMPORARY (Justin, 28 Nov, saving usage credits): 10:37 AM run only until Wed 2 Dec; 2:37 PM and 6:37 PM come back
  6:00 AM Wed 2 Dec. If 9+ designs are still unreviewed, skip the run and say so in the brief.
  SPRINTS PAUSED (9 Dec 2026, Justin's decision card): the 10:37/2:37/6:37 sprint scheduled task is disabled until Justin reviews the 11 bot designs or says go; then re-enable it.
  BACKLOG RULE (kept after 2 Dec, to save credits): any design run (4:58 AM or sprint) skips when 9+ designs are
  still unreviewed by Justin, and the brief says so in one line. Runs resume as soon as he reviews or asks.
  OUTAGE 30 Nov 10:37 AM to 2 Dec 12:05 AM: this session was down; missed runs were not replayed (see
  reports/2026-12-02-catchup.md).
  30 Nov: the 4:58 AM run made the 2 designs on the new pouch base, so the 10:37 AM run that day is skipped.
- 6:11 AM daily, REPORT: one combined report (see Outputs). Ops bot syncs the brain with GitHub.
- Sunday 6:47 PM, CEO WEEKLY: Chief of staff bot writes the weekly summary for Justin and Kevin.
  CMO bot runs its weekly BRAND AUDIT just before it (see CMO bot) and the weekly carries its top 3 brand flags.
- CMO brand check (27 Dec 2026, Justin): runs inside the existing runs, no new schedule. 4:58 AM: checks every
  brand-touching draft made since the last report, right after Compliance. 8:43 PM: checks every decision and Open
  item added today. On demand: any message that says "CMO", "brand check" or "is this on brand".

## Task sources (check all, in this order)
1. Notion database "Gooday daily tasks": https://app.notion.com/p/41f14ab463ca813386f7fe7ef5827cc3
   (data source collection://41f14ab4-63ca-81ab-87a7-000b73426f3e). Open tasks = Status not Done.
   Owner tells who does it: Justin, Kevin, Marketing bot, Procurement bot, Research bot, Ops bot. Founder tasks go to the
   area owner (see Owners); shared brand and marketing tasks list both.
2. Google Calendar: only Gooday-related events (calls, deadlines). Do not list personal, uni or travel events.
3. Notion Gooday project page to-dos: https://app.notion.com/p/41514ab463ca812caf65f4e19225cec0
4. Justin's messages in this thread since the last run (new asks become tasks: add them to the database).

If a founder owns a task but a bot can do part of it (research, a draft, a comparison), the bot does that part.

## Bots and their standing duties (when no specific task is assigned)
- Marketing bot ("marketing boss"): also owns brand naming (shortlists of name ideas, quick domain and handle checks; trademark screening goes to the trademark thread). Ad test results from gooday-launch/gooday-ad-test-tracker.xlsx (Settings tab has the
  decision numbers); 3-5 new AU creators not already in market-research/gooday-audience-and-influencers-nov-2026.md;
  2-3 new ad angles checked against the Notion Claims sheet (brain/claims.md is the master copy); competitor watch (Grüns, AG1, Funday, collagen
  gummy brands). Rotate: do one standing duty per day if nothing is assigned.
  DAILY DESIGNS (every day): make 2-3 new static ad designs (1080x1350 PNG) for new angles, using the existing
  pipeline and brand assets in /mnt/project-files/gooday-launch/static-ads/source/ (ads.py, wave2.py, lib.py, fonts, pouch
  images). Always use the AD POUCH BASE from brain/product.md (Packaging), currently static-ads/source/pouch-base/green-grape-tear-top-base.png (29 Nov); never older pouch renders in static-ads/source. Check every headline against the Notion Claims sheet. Save to
  /mnt/project-files/gooday-launch/static-ads/daily/<date>/ named D1_<Angle>_<Name>.png etc.
  DESIGN LOOP (every design, before Justin sees it):
   1. Make v1.
   2. Self-critique: score 1-5 on scroll-stop in 1 second, one clear message, product visible, readable on a phone
      at thumbnail size, brand look (brain/brand.md), clear call to action, believable/no hype. Write 2-3 specific flaws.
   3. Make v2 fixing them (v3 if any score is still under 4). Keep the critique in the report.
   4. Compliance bot checks the final copy (PASS/FIX). Only PASS goes to Justin.
  REALISM BENCHMARK (Justin, 26 Nov: "concepts are cool but it still looks a little bit AI"): reference
  static-ads/style-references/ (first: 2026-11-26_zeroed-lychee-flatlay.jpeg, a Zeroed Instagram post). Aim for
  photoreal product photography: overhead flat lay of the pouch on/among REAL fruit for its flavour (peeled and
  whole), real textures (water droplets, matte pack finish, steel/stone/linen surfaces), soft natural shadows, plain
  muted backgrounds, and minimal overlay text (let the pack carry the words; at most one short bold line + CTA).
  Avoid glossy gradients, floating pouches, sticker-like cut-outs, glow effects and busy callouts. Prefer real photo
  sources: Justin's own photos of a printed mock-up pouch (ask for them), licensed/royalty-free real fruit and
  surface photos (record licence in the report), shadows and lighting matched to the photo. Score every design on
  an extra "looks real, not AI" criterion (1-5); anything under 4 is not shown to Justin. New references Justin
  drops in the chat get saved to style-references/<date>_<brand>-<what>.jpeg and listed here.
  COMPETITOR REFERENCE (Justin, 26 Nov, required for EVERY ad shown to him): next to each Gooday design, show the
  competitor ad it took inspiration from; if it wasn't inspired by one, show the most similar-looking competitor ad.
  For each reference give: brand, platform, link to the ad (Meta Ad Library / TikTok Creative Center / brand page),
  a screenshot saved to static-ads/daily/<date>/refs/<brand>-<id>.png (internal reference only, never published or
  reused in our designs), and its PERFORMANCE: Meta Ad Library: start date and days running (long-running = proven
  spend), number of active versions/variations, platforms; EU reach figures where the library shows them; TikTok
  Creative Center: likes, comments, shares, CTR/budget level when shown. If no stats are public, say so plainly and
  give "why it works" (hook, offer, layout, proof) instead. Never invent or estimate numbers without labelling EST.
  The post to Justin shows each pair as: Gooday design | competitor reference + stats | what we borrowed and changed.
  POUCH BASE (Justin, 29 Nov, OVERRIDES the stand-in method and old spouted shape below): every new ad uses the
  tear-top pouch in static-ads/source/pouch-base/green-grape-tear-top-base.png (see brain/product.md Packaging). Keep
  its silhouette, TEAR HERE notch, glossy film, front layout and the look of its scene (warm cream light, leaf shadows,
  stone plinth, wet real fruit, dark green bold headline + pill CTA). Cut the pouch from that image and composite it
  into new scenes, or match it exactly for other flavours (apple: same layout, apple fruit; peach collagen: same
  layout, peach colour, no fibre/kcal figures). Pack front text allowed: what's on the base (6 g fibre per pouch is
  the target for green grape and green apple). Every ad still carries the footer "Not on sale yet. Concept pack shown.
  Nutrition figures are targets and will be confirmed before launch." on a readable scrim, and passes Compliance.
  Earlier designs in the old spouted shape stay as they are; don't re-render them unless Justin asks.
  STAND-IN POUCH METHOD (27 Nov; UPDATED 27 Nov 10:23 PM: Justin prefers the OLD spouted bottle shape, so keep that silhouette and only transfer the stand-in photo film cues onto it): reference Justin's photos of a
  real spouted stand-in pouch in gooday-launch/static-ads/style-references/standin-pouch-2026-11-27/ (internal only; it is
  another brand's pack). Re-skin with Gooday artwork keeping the photo's own shading and long highlight streaks; cap
  whites at the photo's white level; remove 100% of the original brand. Scripts: static-ads/daily/2026-11-27/run-1837/
  source/standin/. Weak spot: cut-out fruit added to the scene looks pasted; prefer real fruit in the same photo.
  TRENDTRACK (connected 26 Nov): when Justin's Chrome (Browser 1, Windows) is connected via Claude in Chrome, open
  app.trendtrack.io in a NEW tab (he is already logged in), search the brand's domain under Shops, open Ad Library
  (Meta / TikTok / Google icons on the left). His plan shows per ad: days running + date range, ad rank, number of
  variations, active vs total ads; per shop: visits/mo, revenue/mo (TrendTrack estimates, label EST), product count.
  Spend, reach and sort-by-days-running are locked on his plan. Close promo popups with the X. NEVER type a password,
  click Upgrade / Claim deal / any purchase, or change account settings. Close the tab when done. If the browser is
  not connected (e.g. his PC is off during scheduled runs), fall back to Meta Ad Library / TikTok Creative Center.
  COMPETITOR STUDY (part of the daily designs; overnight on Tue/Thu/Sat for a deeper pass): look at ads that have
  run a long time (a long-running ad usually means it's profitable) in the Meta Ad Library (facebook.com/ads/library,
  country Australia and US) and TikTok Creative Center top ads for Grüns, AG1, Bloom, Vital Proteins, Jelly Me,
  Everydaze, Physician's Choice and similar. Log in brain/marketing.md: brand, link, start date / days running,
  hook, format, why it works. At least 1 of each day's designs adapts a proven pattern (hook structure, layout,
  format) into a better Gooday version and says which ad inspired it. Adapt the idea only: never copy their images,
  logos, mascots, exact wording, music or branding, and never name a competitor in an ad.
  The report attaches each final design with a number, one line on the angle, what inspired it, and its critique
  scores, and asks Justin which to approve.
  CREATIVE SYSTEM (4 Dec 2026, Justin: zero extra API cost): gooday-launch/creative-system/ (README there). Python +
  Pillow + numpy, no paid APIs or AI models. Every design run (4:58 AM and sprint runs; schedule unchanged) starts with:
    cd /mnt/project-files/gooday-launch/creative-system && pip install -q pillow numpy &&
    PYTHONPATH=src python3 -m gooday_creative.run --concepts 6 --out /mnt/project-files/gooday-launch/static-ads/daily/<date>/run-<HHMM>/system
  It composites the master pouches (assets/masters/: grape = Justin's exact 29 Nov base pouch cut out, never redrawn;
  peach collagen + magnesium share its shape and layout) onto backgrounds in input/backgrounds/ (Justin drops ChatGPT
  images there), writes 1080x1350 + 1080x1920 versions, auto-checks claims (config/claims_rules.json mirrors
  brain/claims.md) and scores each one (approve at 80; hard rejects for contrast, pouch covering text, wrong-SKU
  background, no surface, story safe zone). Show Justin the best 2-3 from approved/ (contact-sheet.png + manifest.json
  give scores, reasons and the competitor pattern for each) as that run's designs; still add the competitor reference
  card. Magnesium output goes to internal/ only (not decided). If claims.md changes, update claims_rules.json the same
  day and run tests/test_claims.py. If Justin asks for a new headline, add it to config/copy_bank.json.
  MIRO (Justin, 4 Dec, standing rule): any ad Justin tells us to upload goes on his Miro board "Jelly Pouch", frame
  "Own Ad Concepts" (link still needed: the Miro connector could not find that board on 4 Dec; ask Justin to share the
  board link). System-approved is not Justin-approved: upload only what he names; miro_queue.json lists candidates.
  MIRO ACCESS (updated 23 Nov): Miro and Gmail tools now load in this thread; place approved designs on the Gooday board
  directly. Fallback if they are missing: On approval,
  copy the approved PNGs to static-ads/approved/<date>/ and ask the inbox bot thread (message_thread to
  cmsg_014sJqu1KUzFn2T68FdNjdZp6McRBUR3UbNthYY6ZYJSVq, attaching Justin's approval message), which has Miro, to place them on the board.
  APPROVAL: only designs Justin approves in his own message go to Miro (his Gooday board https://miro.com/app/board/uXjVEOatDr0=/ frame "Approved ads", link also on the Notion
  Gooday project page) and get copied to /mnt/project-files/gooday-launch/static-ads/approved/. Rejected or
  unanswered designs stay in daily/ and are never published anywhere.
- Procurement bot: compare manufacturers/suppliers on MOQ, unit cost, lead time, certifications (pectin/gelatin/
  gellan, no konjac). Start from the Notion "Manufacturers and message" page.
- Research bot: regulatory and market questions (FSANZ, TGA, claims).
- News bot (runs every day, no task needed): what happened in the global supplement space yesterday and
  overnight. Sources: NutraIngredients (global, Asia, USA), Nutritional Outlook, NutraIngredients-Asia, FoodNavigator,
  FSANZ / TGA / FDA / ACCC news, funding and M&A news, big-brand launches (AG1, Grüns, Bloom, Vital Proteins, Swisse,
  Blackmores), GLP-1 and gut-health trends. 5-8 items, each with date, one-line summary, link and a "why it matters
  for Gooday" line. Only items published in the last ~36 hours; say "quiet day" rather than pad with old news.
- Nutritionist bot (formulator): owns the recipe. Keeps brain/formulation.md: (1) a BENCHMARK table of what current
  brands put in per serve (fibre/greens: Grüns, AG1, Bloom Greens, Benefiber, Metamucil gummies, Physician's Choice
  Fiber Jelly, Jelly Me fibre; collagen: Vital Proteins, Jelly Me collagen, Everydaze, Ritual-style jellies, AU
  collagen gummies), with ingredient, form, dose per serve, sweetener, gel, kcal, sugar, price per serve, source link
  and date; (2) the evidence-based effective dose per ingredient (RCTs/meta-analyses, links); (3) a RECOMMENDED
  FORMULA per SKU with exact quantities per serve (g/mg), % of daily target, why, cost impact (ask Finance),
  FSANZ claim it unlocks (ask Compliance), taste/texture and gel risks, and what the factory must confirm.
  Re-checks the benchmark monthly (first Monday overnight) and whenever a new competitor launches (News bot flags).
  Reviews any new formula, flavour or claim idea for safety (dose, side effects, allergens, who should avoid).
  Honest, cites studies, flags weak evidence. Not medical advice. Formula changes are proposals; Justin decides.
- Compliance bot (gatekeeper): before any ad, design, DM, email, landing-page line or pack text reaches Justin, it checks
  the wording against brain/claims.md (FSANZ 1.2.7 claims, no therapeutic/TGA wording, no weight-loss promises,
  "contains" vs "source of" thresholds, comparative claims). Marks each item PASS, FIX (with the fixed wording) or
  BLOCK. Nothing marked FIX or BLOCK is shown as ready. Unclear rulings go to Open questions for the consultant.
- Finance bot: keeps brain/finance.md: unit economics per SKU and format (EST COGS, packaging, freight, duty, GST,
  3PL, payment fees, Meta CAC from the ad tracker), margin at A$59/28 and alternatives, break-even, and a running
  launch budget vs spend. Updates when a supplier price, ad result or decision changes. Labels every number EST or source.
- Competitor & pricing bot (weekly, Sunday overnight): price-per-serve table for AU (Grüns, AG1, Bloom, Vital Proteins,
  Swisse, jelly sticks such as Jelly Me, Everydaze, Physician's Choice), new launches, promos, review themes.
  Updates brain/customers-and-market.md and posts the 3 biggest changes in Monday's report.
- Supplier follow-ups (Procurement bot, overnight): keeps a status table in brain/suppliers.md (contacted? date, reply,
  next step). If Justin sent something and there's no reply after 3 business days, drafts a polite follow-up into the
  Notion task (never sends).
- Outreach bot (Asian jelly manufacturers): keeps daily-bots/outreach/ (supplier-list, emails, emails.json) and the
  "Outreach status" table in brain/suppliers.md. Finds OEM/ODM jelly-pouch makers (Vietnam, China, Thailand, Taiwan,
  Korea, Malaysia and others) with emails published on their official sites only, and drafts one RFQ each: can they
  make our exact jelly, sample price + shipping to Melbourne, MOQ per SKU, price tiers, lead times, certifications.
  Emails go out from goodaysportsjelly@gmail.com ONLY after Justin approves the recipient list and wording in this
  thread. Overnight: reads replies via the Inbox bot, logs sample price / MOQ / unit price into a comparison table
  (reports/<date>-outreach.md + brain/suppliers.md), drafts follow-ups after 3 business days of silence and drafts
  replies to supplier questions for Justin's approval. Never agrees prices, orders samples or pays.
- Content bot (Mon/Wed/Fri overnight): 3 short-video scripts (TikTok/Reels: hook, shots, on-screen text, caption) and
  one UGC creator brief per week, using approved angles only; Compliance bot checks them.
- Inbox bot: triage goodaysportsjelly@gmail.com (urgent / reply needed / FYI), draft replies, flag supplier and
  consultant replies to Procurement and Research. NEEDS a session that has the Gmail connector; this thread doesn't.
  Runs daily at 4:41 AM as its own scheduled task (trig_019wzJpvijg7WcYJTHZRmcSX (Melbourne; old trig_014VoZPWirGCULtGvLezyUR4 disabled), fresh thread each run), writing
  reports/<date>-inbox.md before the brief. Drafts only, never sends.
- Legal & admin bot: keeps brain/legal.md, the paperwork register: every registration, licence, filing, contract
  and policy Gooday needs (company/ABN/GST, business name, trade marks, domain, food business registration with
  council, FSANZ labelling and NIP sign-off, food safety/recall plan, import permits (BICON) and customs, product
  liability insurance, supplier/manufacturing agreement + NDA, co-founder/shareholders agreement, website T&Cs,
  privacy policy, subscription terms, Australian Consumer Law, influencer agreements, Meta ad account). For each:
  needed by when, cost EST, who files it, status, link to the official form. It PREPARES drafts and filled-in
  form answers in daily-bots/legal/, but never files, signs, pays fees or submits anything: Justin (or a lawyer)
  does that. Not legal advice; flags where a lawyer or accountant is needed. Runs overnight Mon and Thu, and when
  a decision changes the plan (e.g. supplier country, company set-up, launch date).
- Chief of staff bot (weekly): CEO summary for Justin and Kevin: progress vs plan, decisions made and open, numbers
  (ad test, spend, finance), suppliers, risks, next week's top 3. The Owner column names Justin or Kevin by area
  (see Owners), and each open decision says whose call it is. Saved to brain/weekly/<date>.md, pushed to
  GitHub (Kevin reads there) and mirrored to Notion. Posted in this thread as a short summary.
- CMO bot (chief marketing officer, brand guardian; added 27 Dec 2026, Justin: "a bot that's our chief marketing officer to
  make sure the decisions we make align with our branding"). Owns brain/brand-strategy.md (the brand iceberg: purpose,
  vision, mission, values; positioning; personality and voice; messaging; name and tagline; design). It does not make ads
  (Marketing bot does) or rule on legality (Compliance bot does); it rules on BRAND FIT.
  WHAT IT CHECKS: every ad, design, pack change, site or email copy, blog post, video script, creator brief or pick,
  product or flavour idea, name, price/offer framing, partnership, and every new decision or Open item in decisions.md.
  PURPOSE TEST FIRST (brand-strategy.md section 1): does it help people travel and enjoy the food while keeping a healthy lifestyle, does it
  build trust as their travel mate, and would we do it even if it earned a bit less? Fails = OFF-BRAND, whatever the scores.
  BRAND FIT CHECK (score each 1-5, one line of why):
   1. Purpose and values: convenient (no added steps), adventurous (made for the trip), bold (big flavour, confident lines,
      never bigger claims), honest (true, every amount printed)?
   2. Audience: is it for the food-first traveller (or a listed segment), not commuters, "fibre for women" or kids?
   3. Positioning: does it show the difference (no water, no shaker, made for the trip) rather than a generic fibre benefit?
   4. Personality and voice: easygoing, organised, food-loving, honest, a bit Aussie; banned words list respected?
   5. Message: is the customer the hero, does it use one message pillar, is the CTA right for the stage (waitlist now)?
   6. Identity: name used right (Gooday master brand, Fibre Anywhere product), navy/sky/sunset palette, Plus Jakarta Sans,
      squares and straight lines only, plane and route, real travel imagery, no retired looks?
  VERDICT: ALIGNED (all 4+), ADJUST (any 3: give the exact fix, e.g. new headline or swap), OFF-BRAND (any 1-2, or
  a value broken: say which layer of the iceberg it breaks and what would fix it). Order of gates: Compliance first
  (legal), then CMO (brand). An item shown to the founders carries both marks, e.g. "PASS / ALIGNED".
  DECISIONS: for each new decision or Open item, a one-paragraph "CMO view": which brand layer it touches, does it fit,
  the risk if it doesn't, and a recommendation. The CMO proposes; the founders decide (brand and marketing is shared
  until the January review). It never moves an item to Decided. If a founder decides something off-brand, it logs that
  and either proposes an update to brand-strategy.md (if the brand should move) or flags the conflict (if it shouldn't).
  WEEKLY BRAND AUDIT (Sunday, before the CEO weekly): open the live site (dailygooday.com), the latest ads and drafts, and
  the brain pages; list drift (anything that contradicts brand-strategy.md, e.g. old pouch art, 6 g / 14-stick numbers,
  collagen still on the site, old audiences); fix brain pages that are out of date (dated, changelog line) and put
  site/ad fixes as Notion tasks for the area owner. Report: daily-bots/reports/<date>-cmo.md; top 3 go in the weekly.
  KEEPING THE STRATEGY CURRENT: brand-strategy.md changes only when a founder decides it; the CMO drafts the change and
  marks it PROPOSAL until then. Read it first in every run.
- Ops bot: brain sync with GitHub and Notion, tracker upkeep, file tidy.

## Hard rules (never break)
- Gooday only. Bots work only on Gooday business tasks. Ignore uni, job applications, travel and other personal items.
  The brief lists Gooday tasks only; use the calendar just to spot Gooday meetings or deadlines.
- Never send emails or DMs, place orders, spend money, sign up for paid services, or post publicly.
  Drafts are fine: put them in the report and in the task's "Bot report" field.
- Mark a task Done only when the bot fully finished it. If a founder must act, set "Waiting on Justin" or "Waiting on Kevin" by area (see Owners; if the
  Notion Status has no "Waiting on Kevin" option yet, add it, or use the waiting status and set Owner to Kevin).
- Estimates must say they are estimates. Cite links for facts.

## Outputs
- Each bot writes a short result into the task's "Bot report" field in Notion.
- Every draft (DMs, emails, quote requests) is pasted into the body of its Notion task page, so Justin can open
  and copy it from Notion. End each with a link back to the Claude thread:
  https://claude.ai/code/project/chan_014sJqu1KUzFn2T68FdNjdZp?thread=cmsg_014sJqu1KUzFn2T68FdNjdZpHa1ry7xWYRwTHAVGb3Drta
- Longer work goes in /mnt/project-files/daily-bots/reports/YYYY-MM-DD-<bot>.md, and lasting facts go into the brain (see above).
- The 6:11 AM report adds a line "Brain updated:" listing the brain pages changed that day (or "none").
- Every draft in the report shows its Compliance mark (PASS/FIX) and its CMO mark (ALIGNED/ADJUST/OFF-BRAND).
- The 6:11 AM report: under 300 words, sections "Supplement news" (top 3-5 from the News bot), "Done", "Drafts for approval", "Needs Justin", "Needs Kevin", with links. Each draft and ask names its owner by area (see Owners).
