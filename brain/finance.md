# Finance: unit economics v1

Finance bot, 23 Nov 2026 (status checked 29 Nov 2026). **First indicative price: Bionutricia (MY), 25 Nov** (section 12); no firm quote yet. **JoyGlo (CN), 27 Nov: MOQ ~8,500 pouches/flavour, pouch and freight costs, no jelly price yet** (section 13). Tombow (JP) gave MOQ and terms on 24 Nov, no price (see [suppliers.md](suppliers.md)). Nearly every cost here is still **EST**. Facts with a source are linked. Assumptions: FX A$1 = US$0.65 = ฿23.5 (EST); CNY 1 ≈ A$0.21 (EST). "Unit" means one serve (one stick or one pouch). "Pack" means one bag of 28 (or 14). Mid-points are used where a range exists. Worked model: `../daily-bots/reports/2026-11-23-finance.md`.

**Update 29 Dec 2026 (founder decisions, see [decisions.md](decisions.md)):** the box is now **10 sticks of 25 g, 5 g fibre per stick**; **collagen is on hold**. Section 14 has the 10-stick box economics. Sections 1 to 13 (14 and 28-packs, pouches, collagen) are kept as history. Prices and trip sizes decided 30 Dec: section 16.

**Update 12 Dec 2026 (founder decisions, see [decisions.md](decisions.md)):** format is the **25 g stick**; **14 per pack** is the core offer with a 28-pack also offered; **free shipping on all orders**; free waitlist, no paid pre-orders or deposits for now. Shipping costs in section 2 are updated; the section 3 contribution figures still use the old A$10 / A$7.50 shipping, so take about A$5 off every 28-pack figure and about A$3.50 off every 14-pack figure (EST). Pouch columns are kept for reference only.

## What this page says
1. **The 20 to 30 g stick is the money format.** The 28-pack weighs about 1 kg as sticks and about 3.8 kg as 120 g pouches. The pouch costs more to make and far more to post, and it never beats the stick.
2. **Best case: a Sand-M stick at A$59 for 28.** It lands at about A$0.36 a stick (EST), has an 80% gross margin and makes about A$27.70 contribution per order before ads (EST). Taiwan sticks make about A$19.60 (EST). NHP sticks make about A$10.30 (EST). The Taiwan pouch makes about A$2.50 (EST). The NHP pouch loses money at A$59.
3. **Ads decide everything.** The tracker's A$10 cost-per-signup target ([Settings tab](../gooday-launch/gooday-ad-test-tracker.xlsx)) gives a cost per first order of about A$67, if 15% of signups buy (EST). That is more than one order's contribution in every scenario, so Gooday needs subscribers who stay for 3 or more orders.
4. **Sea freight only, except for samples.** Air freight is about A$0.30 a stick and A$1.10 a pouch (EST). That cuts the Sand-M stick to about A$21 contribution and pushes every Asian pouch below zero.
5. **The first batch costs A$12k to A$41k (EST)** at the shortlisted MOQs. TCI's 200k MOQ needs about A$150k. For comparison, the lean launch budget is A$2.8k.

## 1. Landed cost per unit (EST unless linked)

| Per unit, A$ | Sand-M TH stick | Sand-M TH pouch | Taiwan stick | Taiwan pouch | NHP AU stick | NHP AU pouch |
|---|---|---|---|---|---|---|
| Ex-works jelly + fill | 0.24 | 0.38 | 0.50 | 0.75 | 0.85 | 1.10 |
| Printed film / spout pouch | 0.05 | 0.15 | 0.05 | 0.15 | 0.10 | 0.15 |
| Sea freight (LCL, incl. broker, port, biosecurity fees) | 0.07 | 0.12 | 0.07 | 0.12 | 0.03 road | 0.04 road |
| *Air freight instead* | *0.30* | *1.10* | *0.30* | *1.10* | n/a | n/a |
| AU import duty | **0%** (TAFTA)¹ | 0% | **5%** general rate² = 0.03 | 0.05 | none | none |
| **Landed (sea)** | **0.36** | **0.65** | **0.65** | **1.06** | **0.98** | **1.29** |

Basis: the Sand-M figure is ฿5 to 9 ex-works ([procurement report](../daily-bots/reports/2026-11-22-procurement.md); the Watsons shelf price of ฿20 and the Bangkok price of ฿102 for 4 support it). Taiwan is Wel-Bloom/TCI at A$0.40 to 0.70. NHP is A$0.90 to 1.60 a pouch, excluding formulation. The pouch fill is EST at 1.5x the stick (four times the mass of base jelly, the same actives). The collagen SKU adds about A$0.13 to 0.20 a unit (EST: ฿3 to 5 at Sand-M).
¹ Australia's tariffs on Thai-origin goods reached zero by 2015 ([DFAT TAFTA outcomes](https://www.dfat.gov.au/trade/agreements/in-force/tafta/Pages/key-outcomes-of-the-thailand-australia-free-trade-agreement)). This needs a TAFTA origin declaration. ² Taiwan has no FTA with Australia. 5% is EST for HS 2106.90 (food preparations), so check the HS code with a customs broker.

**GST.** Import GST is 10% of customs value + duty + freight. It is paid at the border and claimed back on the BAS, so it costs cash but not margin. On sales, this page **assumes the price includes 10% GST** (EST: the ATO treats confectionery and supplements as taxable, see [ATO taxable food](https://www.ato.gov.au/businesses-and-organisations/gst-excise-and-indirect-taxes/gst/in-detail/your-industry/gst-and-food/taxable-food); jelly isn't listed). A$59 incl. GST is A$53.64 net. If the product is GST-free, every order gains about A$5.40.

## 2. Per-order costs (EST unless linked)

| Per order | Stick pack | Pouch pack |
|---|---|---|
| Outer bag/box | 0.80 | 1.20 |
| 3PL pick and pack (A$2 to 5, [Eightx 3PL index](https://eightx.co/blog/australia-3pl-cost-index)) + mailer | 3.00 + 0.60 | 3.00 + 0.60 |
| Shipping, free to customer on all orders (decided 12 Dec 2026). Australia Post EST (12 Dec 2026): 14 sticks about 0.5 kg ≈ A$11; 28 sticks ≈ A$15. Pouch packs would have been A$18 to 22 | 15.00 (14-pack 11.00) | 18.00 to 22.00 |
| Shopify Payments, Basic: 1.75% + 30¢ domestic, 2.9% Amex, 3.5% intl ([Aspire](https://aspireapp.com/en-au/blog/shopify-fees-australia)); blended EST 2% + 30¢ | 1.48 at A$59 | 1.48 |
| Shopify Basic plan A$56/mo (A$42 annual) ([Aspire](https://aspireapp.com/en-au/blog/shopify-fees-australia)) | fixed cost | fixed cost |

## 3. Margin per order (sea freight, before ad cost; all EST)

Gross margin = (net revenue − units × landed − outer bag) / net revenue. Contribution = gross profit − 3PL − mailer − shipping − payment fees.

| Offer (incl. GST) | Sand-M stick | Sand-M pouch | Taiwan stick | Taiwan pouch | NHP stick | NHP pouch |
|---|---|---|---|---|---|---|
| **A$59 / 28** GM · contribution | **80% · A$27.68** | 64% · 14.16 | 65% · 19.63 | 42% · 2.54 | 47% · 10.32 | 30% · −3.76 |
| A$49 / 28 | 76% · 18.79 | 56% · 5.27 | 58% · 10.74 | 30% · −6.35 | 37% · 1.43 | 16% · −12.65 |
| A$69 / 28 | 83% · 36.57 | 69% · 23.05 | 70% · 28.52 | 51% · 11.43 | 55% · 19.21 | 41% · 5.13 |
| A$32 / 14 (price EST) | 80% · 11.21 | 65% · 4.25 | 66% · 7.19 | 45% · −1.56 | 50% · 2.53 | 34% · −4.71 |
| A$59 / 28, **air** | 68% · 21.24 | 13% · −13.28 | 53% · 13.19 | −9% · −24.90 | same as sea | same as sea |

A 14-pack keeps a similar gross margin, but shipping and pick fees halve its contribution. Use it as a trial pack, not as the core offer.

## 4. Ad cost (CAC) tied to the tracker

Tracker Settings (read 23 Nov 2026): target **A$10 per signup**, GO at 8%+ signup rate, STOP under 3%, pause an ad above 2x target (A$20). Daily log is empty, so there is no real CAC yet.

| A$59 / 28 stick | Sand-M | Taiwan | NHP |
|---|---|---|---|
| CAC per first order at A$10/signup and 15% signup-to-buyer (EST) | A$67 | A$67 | A$67 |
| Orders to pay back CAC | 2.4 | 3.4 | 6.5 |
| Highest cost per signup that pays back in 3 orders | A$12.50 | A$8.80 | A$4.60 |

So the A$10 target only works at Sand-M-like costs, or with better than 15% signup-to-buyer conversion. Update the tracker's target once real quotes land.

## 5. Break-even (contribution after fixed costs, ads counted separately)

| Monthly fixed cost (EST) | Sand-M stick | Taiwan stick | NHP stick | Sand-M pouch |
|---|---|---|---|---|
| A$500 (Shopify, apps, insurance, bookkeeping) | 18 orders | 26 | 49 | 35 |
| A$2,000 (plus always-on ads of about A$1.5k) | 72 | 102 | 194 | 141 |
| A$5,000 (plus agency or a part-time hire) | 181 | 255 | 485 | 353 |

One subscriber is about one 28-pack order a month.

## 6. First-batch cash (one SKU, sea freight; EST)

| Scenario | MOQ (EST unless published) | Landed stock | Import GST (refunded later) | Outer bags | R&D, samples | AU lab test | **Cash out** | Packs of 28 |
|---|---|---|---|---|---|---|---|---|
| Sand-M stick | 20k | 7,200 | 720 | 800 | 2,000 (no-konjac reformulation) | 1,500 | **≈ A$12k** | 714 |
| Sand-M pouch | 20k | 13,000 | 1,300 | 1,200 | 2,000 | 1,500 | ≈ A$19k | 714 |
| Wel-Bloom stick | 50k | 32,500 | 3,250 | 1,600 | 1,800 (US$200 fee published) | 1,500 | **≈ A$41k** | 1,785 |
| TCI stick | 200k (published) | 130,000 | 13,000 | 5,000 | 1,500 | 1,500 | ≈ A$150k | 7,140 |
| NHP stick | 10k | 9,800 | 980 (GST on invoice) | 800 | 10,000 (formulation) | 1,500 | **≈ A$23k** | 357 |

Both SKUs roughly double the cash (Sand-M stick about A$23k). Factories often take a 30 to 50% deposit (EST).

## 7. Launch budget vs spend

Totals are from the Notion [ad test launch pack](https://app.notion.com/p/41514ab463ca813fa928ca820f143ae9) (estimates, not quotes). The line split is Finance bot EST.

| Item | Lean A$ | Comfortable A$ | Spent so far |
|---|---|---|---|
| Meta ad test (8 ads × A$10 × 7 days; a second wave if comfortable) | 560 | 1,500 | unknown / 0 |
| Domain, handles, Shopify (3 or 6 months) | 220 | 400 | unknown / 0 |
| Regulatory consultant | 1,000 | 2,500 | 0 |
| Supplier samples + courier | 450 | 1,200 | 0 |
| AU lab tests (micro, nutrition panel) | 0 | 2,000 | 0 |
| Trade mark (1 or 2 classes) | 400 | 800 | 0 |
| Creator gifting / paid posts | 0 | 800 | 0 |
| Mock-ups, print proofs | 200 | 200 | unknown / 0 |
| **Total** | **2,830 (≈2.8k)** | **9,400** | **unknown / 0** |

Neither budget covers a first production batch (section 6).

## Firm these up first
1. **Ex-works price per stick at 20k/50k units**, ask Sand-M and Wel-Bloom. This moves margin more than anything else.
2. **Real cost per signup and signup-to-buyer rate** from the ad test (Daily log is still empty).
3. **GST status of a functional jelly** (ATO ruling or accountant) and the **HS code / duty for Taiwan**.

Open question for founders (not decided): the format numbers point strongly to the stick. See [decisions.md](decisions.md).

## 8. What the RFQ replies will change (24 Nov 2026)
Detail: `../daily-bots/reports/2026-11-24-finance.md`.
- **Unit price tiers (RFQ q4)** replace section 1 "Ex-works jelly + fill". The biggest lever: every A$0.10 a stick moves contribution by about A$2.80 per 28-pack order (EST); A$0.25 a pouch moves it by A$7.00.
- **MOQ and printed-film MOQ (q3)** replace section 6. Film MOQ can be higher than the jelly MOQ and set the real minimum batch.
- **Sample price and shipping (q2)** replace the section 7 samples line.
- **Lead time (q5)** and deposit terms set cash timing (deposit EST 30 to 50%), not margin.
- **Supplier country** sets duty: Taiwan 5% (EST, no FTA); China, Korea, Japan, Vietnam, Malaysia and Thailand have FTAs with Australia, so 0% is likely (EST; needs a certificate of origin; broker to confirm HS code).
- **Who supplies ingredients (q6)** and bovine vs marine price change the collagen adder (A$0.13 to 0.20 a unit, EST).
- Once a written quote lands, the matching cells here change from EST to "quote, <date>".

## 9. Sample budget EST (about 5 suppliers, both SKUs, to Melbourne; 24 Nov 2026)
| Per supplier | Low | Mid | High |
|---|---|---|---|
| Sample fee (Wel-Bloom US$200 refundable is published; others EST) | US$0 | US$80 | US$200 |
| Express courier, 1 to 2 kg (EST) | US$35 | US$60 | US$110 |
| **× 5 suppliers** | **≈ A$270** | **≈ A$1,080** | **≈ A$2,385** |
| Border contingency for collagen/gelatin samples (permit, broker; EST) | A$0 | A$300 | A$800 |
| **Total EST** | **≈ A$270** | **≈ A$1,380** | **≈ A$3,185** |

Duty and import GST EST A$0 if each consignment stays under A$1,000. Not included: AU lab screen before tasting (EST A$150 to 300 a sample; test the 2 or 3 finalists only) and stage-2 custom prototypes (R&D EST US$0 to 500 each, top 2 only). The mid case sits near the "comfortable" A$1,200 samples line in section 7 and well above the "lean" A$450. Suggested (Justin decides): stock samples first, courier quote in writing before paying anything, collagen samples only from finalists.

Update 25 Nov 2026: Bionutricia R&D is US$100/SKU (quote, credited on bulk; courier extra). Thai benchmark packs already bought (EST A$75 to 110). Revised total EST ≈ A$500 low / A$1,650 mid / A$3,300 high. Detail: `../daily-bots/reports/2026-11-26-finance.md` §3.

## 10. Fibre dose cost: 6 g vs 7 g vs 10 g (25 Nov 2026, all EST)
Detail: `../daily-bots/reports/2026-11-25-finance.md`. Sand-M stick base, sea freight.
| Per serve, A$ | 6 g (30 g stick) | 7 g (30 g, current) | 10 g (40 g stick) | 10 g (120 g pouch) |
|---|---|---|---|---|
| Ingredients (Nutritionist EST) | 0.12 | 0.15 | 0.18 | 0.18 |
| Landed | 0.33 | 0.36 | 0.44 to 0.47 | 0.68 |
| Contribution per A$59/28 order | ≈28.50 | ≈27.70 | ≈24.60 to 25.40 | ≈13.30 |
The 40 g stick adds ~280 g per 28-pack; if it crosses a postage band, add ≈A$1 to 2 per order (EST). Finance view: keep 7 g for launch; a 10 g SKU needs about A$2 more per pack, or better conversion.

## 11. Tombow (Japan) terms and first-batch cash (24 Nov 2026)
Tombow email 24 Nov: 25 g stick, MOQ ~37,000 sticks per SKU (pouch ~150,000), JPY only, **100% paid in advance** (development, printing, production). No price yet. EST cash for one SKU: stock A$16.7k to 24.1k (A$0.45 to 0.65 a stick, EST) + development/film A$1.5k to 3k + sea freight ≈A$2.6k + lab A$1.5k ≈ **A$22k to 31k**, all before shipping. Duty likely 0% under JAEPA (broker to confirm). A 5% yen move ≈ A$1k.

## 12. First quote (Bionutricia, 25 Nov 2026) and pilot vs Tombow (all EST unless "quote")
Detail: `../daily-bots/reports/2026-11-26-finance.md`. Bionutricia indicative (quote 25 Nov 2026, ex packaging, freight, bank charges): 150 g pouch US$1.50 to 2.00 at 5,000 MOQ; 30 g sachet US$0.60 to 0.80 at 30,000 MOQ; foil 4 rolls × US$250 to 320; R&D US$100/SKU.
| One SKU, sea, A$59/28 | Units | Cash out | Landed / serve | Contribution / order |
|---|---|---|---|---|
| Tombow stick (100% JPY prepaid; price EST) | 37,000 | A$22k to 31k | A$0.55 to 0.80 | A$15 to 22 |
| Bionutricia pouch 150 g | 5,000 | A$18k to 23k | A$2.86 to 3.78 | **−A$48 to −74** |
| Bionutricia sachet 30 g | 30,000 | A$37k to 48k | A$1.04 to 1.36 | −A$0.40 to +8.60 |
| Sand-M stick (unquoted) | 20,000 | ≈ A$12k | ≈ A$0.36 | ≈ A$27.70 |
Finance view: the 5k pouch is a paid experiment (it loses money on every pack); Tombow is positive per pack but needs about A$20k to 29k of cash at risk per SKU before any sale, plus FX risk. Wait for the 27 Nov follow-ups (Sand-M, Litafood) and Tombow's answers. Founders decide.

## 13. JoyGlo (China) pilot: 100 g pouch, plain pouch + stick-on label (29 Nov 2026; EST unless "JoyGlo")
Source: JoyGlo email 27 Nov 2026 ([suppliers.md](suppliers.md), `../daily-bots/reports/2026-11-28-procurement.md`). JoyGlo facts: MOQ ~8,500 pouches/flavour (100 g); plain foil/clear spout pouch CNY 0.3 to 0.4 (≈A$0.06 to 0.08) with **no packaging MOQ**; custom printed pouch MOQ 100k/flavour + plate ~CNY 5,000/flavour (≈A$1,050, refundable after 40× plate spend); samples free, **sample freight CNY 900 to 1,200 (≈A$190 to 250)**; **jelly price only after recipe (NDA first)**. Formula cost unchanged: A$0.17 fibre / A$0.24 collagen per pouch ([formulation.md](formulation.md), 24 Nov), inside the ex-works line below.
| Per 100 g pouch, A$ | Low | High |
|---|---|---|
| Jelly + fill, ex-works (EST CNY 1.5 to 3.0; no quote) | 0.32 | 0.63 |
| Plain spout pouch (JoyGlo) | 0.06 | 0.08 |
| Stick-on label (EST) | 0.03 | 0.05 |
| Sea freight LCL (EST) | 0.10 | 0.12 |
| AU duty (0% EST under ChAFTA; certificate of origin, broker to confirm) | 0 | 0 |
| **Landed (sea)** | **0.51** | **0.88** |
| A$59/28 gross margin · contribution (pouch pack costs, section 2) | 71% · A$18.10 | 52% · A$7.70 |
| **First-batch cash, one flavour** (stock 8,500 + import GST 10% + 304 outer bags + sample freight + AU lab A$1.5k + R&D A$0 to 1k) | **≈ A$7k** | **≈ A$11k** |
- Lowest cash-at-risk of any option so far (Sand-M stick ≈A$12k unquoted, Tombow A$22k to 31k, Bionutricia pouch A$18k to 23k). Each extra flavour or the collagen SKU adds about A$5k to 9k. A printed pouch would add ≈A$7k to 9k of pouches + ≈A$1k plate per flavour: keep plain + label for the pilot.
- **Price gate for the indicative ask (D1):** break-even before ads needs ex-works jelly under ≈CNY 4.3 (A$0.90) a pouch; ≥A$14 contribution (the Sand-M pouch level) needs under ≈CNY 1.9 (A$0.41).
- Sample freight A$190 to 250 sits at the section 9 mid case per supplier; ask whether it covers both SKUs (D1 q5).

## 14. 10-stick box, 5 g fibre (29 Dec 2026; all EST, no stick quote yet)
Basis: Justin 29 Dec ([decisions.md](decisions.md)): 10 × 25 g sticks per box, 5 g fibre per stick, fibre only (collagen on hold). Fibre ingredients about A$0.12 a stick at 5 g (between the 4.5 g A$0.11 and 7 g A$0.15 figures in [formulation.md](formulation.md)), so landed per stick is about A$0.03 under section 1: **Sand-M-type A$0.33, Taiwan-type A$0.62, NHP-type A$0.95** (sea). Per order: box A$0.80, 3PL A$3.00 + mailer A$0.60, **free shipping about A$10.50** (10 sticks + box ≈ 0.35 kg, Australia Post small parcel EST, check the live rate), payments 2% + 30¢. Price includes GST.

| 10-stick box (incl. GST) | Per stick | Sand-M-type GM · contribution | Taiwan-type | NHP-type |
|---|---|---|---|---|
| A$24.95 | A$2.50 | 82% · A$3.68 | 69% · A$0.78 | 55% · −A$2.52 |
| **A$29.95 (suggested)** | A$3.00 | 85% · **A$8.13** | 74% · **A$5.23** | 62% · A$1.93 |
| A$34.95 | A$3.50 | 87% · A$12.57 | 78% · A$9.67 | 68% · A$6.37 |

- Shipping is the biggest cost on a single box (about 35% of net revenue at A$29.95). Two boxes in one parcel add only about A$1 to 2 postage EST, so a 2-box order or subscription roughly doubles contribution per parcel. This is the case for keeping (or adding) a bigger box later.
- At the A$67 CAC per first order in section 4, no single-box first order pays back; repeat orders carry the model, as before.
- **First-batch cash** scales with sticks, not boxes: JoyGlo's ~8,500 MOQ per flavour = 850 boxes; Tombow-style 37k sticks = 3,700 boxes. Box print MOQ to check with each supplier.
- Founding travellers perk: it applies to the first 100 paid orders (decided 29 Dec), so its cost is the discount × 100 orders. Size it once the offer wording and price are set.

## 15. First stick quote: ACORN (Guangzhou), 10-stick box (29 Dec 2026; chat quote, indicative)
Source: group chat with Tomson Huang (ACORN), screenshots from Justin 29 Dec 2026 ([suppliers.md](suppliers.md)). Not a written quote or an order. FX EST A$1 = US$0.65 (same as the rest of this page).

| Per 1,000 boxes | US$ | A$ EST |
|---|---|---|
| Product, US$2.65 a box (chat) | 2,650.00 | 4,077 |
| Freight, 230 kg × US$3.79/kg (chat, 20 Dec) | 871.70 | 1,341 |
| **Total** | **3,521.70** | **5,418** |
| **Per box** | **3.52** | **5.42** (A$0.54 a stick) |

Not in these figures (unknown, ask): AU duty (likely 0% under ChAFTA with a certificate of origin, EST), import GST 10% (about A$540, cash only, claimed back on the BAS), customs broker and biosecurity fees, delivery from port or airport to Melbourne, AU lab test (A$1.5k EST, section 9), samples. If printed sticks and box are **not** included, add about A$0.80 a box (section 2).

**Per order at free shipping** (section 14 costs: 3PL A$3.00 + mailer A$0.60, shipping A$10.50, payments 2% + 30¢; box assumed included in the quote):
| 10-stick box (incl. GST) | GM · contribution | If the box is extra (+A$0.80) |
|---|---|---|
| A$24.95 | 76% · A$2.36 | A$1.56 |
| A$29.95 | 80% · **A$6.81** | A$6.01 |
| A$34.95 | 83% · A$11.25 | A$10.45 |

- ACORN lands at about A$0.54 a stick, between the Sand-M-type (A$0.33) and Taiwan-type (A$0.62) estimates in section 14, and the whole first batch is about **A$5.4k + GST + fees**, the lowest cash-at-risk so far (JoyGlo pouch pilot A$7k to 11k, section 13).
- 1,000 boxes = 10,000 sticks. At 230 kg, the freight rate looks like air or express rather than sea; if so, a sea quote could cut the A$1.34 a box.
- Weight check: 230 g a box vs 250 g of jelly alone in 10 × 25 g sticks. Confirm stick size and fibre per stick before using these numbers for the price.

## 16. Launch prices: three trip sizes (decided 30 Dec 2026; margins EST)
Prices from [decisions.md](decisions.md) 30 Dec. Not public during the waitlist. Cost per box uses the **ACORN chat quote, A$5.42 landed-ish** (section 15, unconfirmed), with the section 14 estimates for comparison. Per order: 3PL A$3.00 + mailer A$0.60, payments 2% + 30¢, free shipping EST A$10.50 (1 box), A$12.00 (2), A$13.50 (3) (Australia Post EST; check live rates). Box assumed included in the ACORN price.

| Trip size (incl. GST) | Per stick | ACORN A$5.42/box: GM · contribution | Sand-M-type (A$4.10/box incl. box) | Taiwan-type (A$7.00/box incl. box) |
|---|---|---|---|---|
| The Getaway, 1 box, A$29.95 | A$3.00 | 80% · **A$6.81** | A$8.13 | A$5.23 |
| The Travel Buddy, 2 boxes, A$54.95 | A$2.75 | 78% · **A$22.12** | A$24.76 | A$18.96 |
| The Long Haul, 3 boxes, A$74.95 | A$2.50 | 76% · **A$32.98** | A$36.94 | A$28.24 |

- The Travel Buddy makes about 3× the contribution of The Getaway, because shipping and pick fees are paid once per parcel. Steer first orders and the founding travellers perk toward 2 and 3 boxes.
- At the section 4 CAC (about A$67 per first order, EST), only repeat orders pay back acquisition, as before.
- Recheck this table once ACORN confirms stick size, fibre per stick, packaging, freight mode and what is included.

