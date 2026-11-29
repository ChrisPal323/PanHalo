# R01 — Direct competitors and prior art: pot/pan lids with a fan and/or filter

**Project:** PanHalo V2 redesign
**Workstream:** R01 — competitors, prior art, freedom-to-operate flags
**Date:** 23 November 2026
**Status:** complete within the limits stated in section 0.1 (read those limits before relying on anything here)

---

## 0. Read this first

### 0.1 Method and limits of this report

- About 80 web searches were run in English, Chinese, Japanese, Korean and German (product names, crowdfunding trackers, review outlets, patent numbers and patent keywords).
- **Two hard limits hit during the work:**
  1. **Page fetching was blocked.** Every attempt to open a source page directly failed because the host is not on this session's network allowlist (`www.homecrux.com`, `www.kicktraq.com`, `www.yankodesign.com`, `www.trendhunter.com`, `coolthings.com` all failed the same way; I stopped trying further hosts as instructed). Those hosts would have to be allowed in the session's network settings to read the pages in full.
  2. **The shared web-search budget ran out** (200 searches per turn across all research agents) before I finished the patent and China/Korea threads. I did not work around it.
- Consequence: **every fact below comes from search-result extracts of the cited pages, not from reading the full pages.** That is good enough for numbers that several sources repeat (funding totals, prices, headline specs), and not good enough for (a) patent claim language and (b) the Oilvent Kickstarter updates and comments. Both are flagged UNVERIFIED and listed as follow-ups in section 14, with the exact URLs to open by hand.
- Nothing in this report is legal advice. The patent section is an engineer's triage list for a patent attorney, not a freedom-to-operate opinion.

### 0.2 Provenance tags used

| Tag | Meaning |
|---|---|
| [crowdfunding page] | Kickstarter / BackerKit page data (campaign totals, FAQ text) |
| [vendor claim] | Number published by the seller or repeated by press from the seller's material; not independently tested |
| [datasheet] | Manufacturer spec table or user manual |
| [review measurement] | A reviewer measured it (method quality varies; stated where known) |
| [review opinion] | A reviewer's qualitative judgement |
| [patent record] | Google Patents / USPTO / Justia bibliographic data as shown in search results |
| [my estimate] | My own calculation; inputs and formula shown |
| UNVERIFIED | I could not confirm it; reason given |

### 0.3 Bottom line

1. **There is exactly one commercialised "pot lid with a fan and filter": Oilvent.** It raised **$205,906 from 2,054 backers** on Kickstarter (11 Jun to 16 Jul 2024, $1,000 goal) at $69 to $75 early-bird against a claimed $138 MSRP [crowdfunding page]. The Yanko Design "saucepan lid with built-in chimney" article is coverage of Oilvent, not a separate concept.
2. **Oilvent is almost certainly the "similar product that raised about $250k without delivering"** the founder heard about. The verified total is $205.9k, not $250k. Delivery is UNVERIFIED either way: in roughly 15 targeted searches I found no owner review, no unboxing, no retail or Amazon listing and no official store 28 months after the campaign closed; the last sign of creator activity is a Kickstarter page edit dated 28 April 2025.
3. **Oilvent is not an enclosure.** It is a 38 cm stainless mesh splatter screen with a fan, filter and two 18650 cells in the handle. An open mesh cannot contain smoke; it is the configuration the founder already rejected. PanHalo's clear sealed dome is a different and physically stronger architecture.
4. **Nobody in this category publishes an airflow number, a capture efficiency, or a particle/odor removal measurement for a lid.** Oilvent publishes none. That gap is PanHalo's largest marketing and engineering opening.
5. **Open "portable range hoods" need 46 to 106 CFM and are still reviewed as weak on smoke and odor** (AirHood: about 20% room pollutant reduction in one informal monitor test; "smoky or smelly meals would still fill the kitchen"). They are also loud: 56 to 74 dBA by the maker's own table. This is indirect support for hypothesis H1: enclosing the pan, not adding flow, is what makes capture work.
6. **Passive carbon lids already prove containment plus carbon reduces smell** (America's Test Kitchen on the KitchenAid carbon splatter screen: "surprised by how little the bacon smell escaped"), and prove the two failure modes to avoid: an opaque screen you cannot see through, and a carbon layer that saturates and cannot be replaced.
7. **The basic architecture (transparent tempered-glass lid, one central opening, filter housed in the knob, battery fan in the knob, activated carbon, saturation indicator) was filed for patent in 2002, granted in the US in 2006, and has expired** (US 6,997,975 B2, Stefanoni). It is free to use, and it also means PanHalo cannot patent the basic idea. Protectable territory is in the specifics (air-wash inlet ring, radial exhaust, cartridge format, appearance).
8. **One in-force US patent needs an attorney's eyes before the design is published:** US 12,185,869 B2 "Cooking vessel lid and fan system" (granted 7 Jan 2025): a lid with an internal fan under the handle, a vent system, an internal power source and a switch, for cooling food. I could not retrieve its claims.
9. **Price anchors bracket the $79 target comfortably:** passive carbon splatter screens $19 to $25; a passive German filter lid 69.90 EUR; Oilvent $69 to $75 early-bird, $138 MSRP, $100.25 average pledge; open portable hoods $157 to $212. A proven, measured PanHalo at $79 to $99 is defensible.
10. **Consumables are the recurring complaint** ("adding batteries, filters and all that makes it expensive in the long run"). Carbon cartridges in this class last only 10 to 50 cooking sessions. Target a filter set at or under about $10 to $12 lasting at least 30 cooks, with a washable grease stage.

---

## 1. Landscape map

| # | Category | Representative products | Fan | Filter | Encloses the pan | Typical price | Relevance to PanHalo |
|---|---|---|---|---|---|---|---|
| A | Lid with fan + filter | **Oilvent** (only one found) | Yes (in handle) | Steel mesh + PP cotton + activated carbon | **No** (open mesh) | $69-75 EB, $138 MSRP | Direct competitor |
| B | Passive odor/splatter lids | KitchenAid and Farberware carbon splatter screens; cookvision Fritaclean lid; Smoke Deflector Lid; Frywall | No | Carbon cloth or steel filter | Partly (mesh or vented lid) | $19-25; 69.90 EUR | Substitute at the low end |
| C | Open portable / desktop range hoods | AirHood, AirHood 2 / 2 PRO, Airthereal RH180B, Sharper Image, Robam "Dachoo" DEV05, generic Amazon units | Yes | Grease mesh + carbon | No (sits beside the pan) | $40-100 generic; $157-212 AirHood | Main substitute; most-reviewed |
| D | Appliances with odor-filter lids | T-fal Odorless / Tefal OleoClean fryers, Secura fryers | Some | Charcoal cartridge in lid | Yes (appliance) | appliance-priced; filters about $4-20 | Evidence on carbon-in-lid effectiveness and filter life |
| E | Table cooking with built-in suction | Yamazen XGRILL PREMIUM (Japan) | Yes | Filter | No (side suction at the plate) | about 21,800 JPY | Proof that at-source capture sells in Asia |
| F | Concepts and patents | Purifi Pan, Kokair, Augay portable hood; Stefanoni lid patent; Chinese/Korean utility models | Varies | Varies | Varies | n/a | Prior art, design language, FTO |

No Xiaomi-ecosystem, Japanese or Korean **lid-with-fan** product was found (section 6). Absence of evidence only: the search tool is US-centred and thin on Taobao/JD/Coupang/Rakuten listings.

---

## 2. Oilvent deep dive

### 2.1 Campaign facts

| Item | Value | Provenance | Source |
|---|---|---|---|
| Campaign name | "Oilvent: World's Unique Portable Range Hood" by creator "oilvent" | [crowdfunding page] | https://www.kickstarter.com/projects/1429551207/a-groundbreaking-kitchen-product-crafted-for-your-well-bein |
| Tagline on page | "Grease Absorption / Splash Guard / No Installation Needed / Low Noise / Fits in any kitchen / Gift / Dishwasher-Friendly / Works on gas stoves" | [crowdfunding page] | same |
| Funding period | 11 Jun 2024 to 16 Jul 2024 (35 days) | [crowdfunding page] | same |
| Pledged | **$205,906** | [crowdfunding page] | same; BackerKit tracker https://www.backerkit.com/projects/1429551207/a-groundbreaking-kitchen-product-crafted-for-your-well-bein |
| Backers | **2,054** | [crowdfunding page] | same |
| Goal | $1,000 (a marketing-style goal, not a production budget) | [crowdfunding page] | same |
| Average pledge | **$100.25** (= 205,906 / 2,054) | [crowdfunding page] BackerKit; arithmetic checked | BackerKit tracker |
| Earlier aggregator snapshot | $178,563 / 1,804 backers (mid-campaign) | [crowdfunding page] third-party aggregator | https://hugebackers.com/oilvent%EF%BC%9Aworlds-unique-portable-range-hood/ |
| Pricing | Super Early Bird from **$69**; early bird **$75**; claimed MSRP **$138** | [vendor claim] via press | https://www.trendhunter.com/trends/oilvent ; https://www.homecrux.com/oilvent-worlds-first-pot-lid-range-hood/260231/ ; Yanko Design (URL in section 15) |
| Battery + charger set | extra **$19** per one press report (outlet not pinned down) | [vendor claim], low confidence | first-pass search extract |
| Other platforms | No Indiegogo, Makuake, GREEN FUNDING, CAMPFIRE or Wadiz campaign found | search result (absence) | n/a |
| Updates posted | 7 updates; project page shows "Last updated April 28, 2025" | [crowdfunding page] | https://www.kickstarter.com/projects/1429551207/a-groundbreaking-kitchen-product-crafted-for-your-well-bein/posts |
| Post-campaign statement | 1 Aug 2024 Facebook post: "Our project successfully concluded on July 16th and is now in the preparation phase for production." | [vendor claim] | https://www.facebook.com/p/Oilvent-61550574443402/ |

Estimated-delivery month on the reward tiers: UNVERIFIED (rewards page text not retrievable).

### 2.2 Spec sheet (everything that could be found)

| Parameter | Value | Provenance | Source | Confidence / note |
|---|---|---|---|---|
| Form | Flat stainless-steel **mesh splatter screen** with a large handle on top; the handle houses the fan and filter | [vendor claim] via press | https://www.coolthings.com/oilvent-portable-range-hood-and-oil-splatter-guard/ | High |
| Mesh diameter | up to **38 cm** | [vendor claim] | HugeBackers campaign copy (URL above) | High |
| Mesh aperture | **0.5 mm** | [vendor claim] | press listing | Medium |
| Compatible cookware | flat-bottomed pans and woks **20 to 38 cm** (7.9 to 15 in) | [vendor claim] | HugeBackers; https://www.gadgetify.com/oilvent/ | High |
| Weight | **920 g** (about 2 lb). One article prints "33.5 lbs", an obvious unit error | [vendor claim] | Homecrux; Coolthings | High |
| Module dimensions | Not published in anything I could reach | UNVERIFIED | n/a | n/a |
| Fan type | Centrifugal ("centrifugal technology"); removable impeller | [vendor claim] | Trend Hunter; campaign copy | Medium |
| Fan speed | up to **5,200 RPM**, 3 speeds. One outlet prints 52,000 RPM, a typo | [vendor claim] | Gadgetify; BackerCrew https://backercrew.com/oilvent%EF%BC%9Aworlds-unique-portable-range-hood/ | Medium |
| Speed use | low speeds when used as a lid on cookware, high speed when standing on the counter | [vendor claim] | Coolthings | Medium |
| **Airflow (CFM, m3/h)** | **Not published anywhere I could find** | UNVERIFIED | n/a | The single most important missing number |
| Noise | **42 dB** (no distance, weighting or speed stated) | [vendor claim] | Gadgetify | Low as a real-world figure |
| "Efficiency" | "over 90%" grease/oil-fume removal versus "about 75%" for traditional hoods; no test method given | [vendor claim] | Trend Hunter; Worldkings https://worldkings.org/news/world-value-academy/introducing-oilvent-the-revolutionary-portable-range-hood-transforming-kitchen-ventilation | Treat as marketing |
| Filter stages | Steel mesh, then a cartridge of **PP cotton + activated carbon** ("activated carbon sponges" in one article; "as many as 4 different layers" in Yanko) | [vendor claim]; cartridge make-up confirmed in Kickstarter FAQ | Kickstarter FAQ https://www.kickstarter.com/projects/1429551207/a-groundbreaking-kitchen-product-crafted-for-your-well-bein/faqs ; Homecrux; Gadgetify | High |
| Filter washability | PP cotton "can be cleaned", activated carbon cannot; maker recommends replacing the cartridge | [crowdfunding page] FAQ | Kickstarter FAQ | High |
| Filter life | **2 to 3 months at about 10 uses per month** (about 20 to 30 cooking sessions) | [vendor claim] FAQ | Kickstarter FAQ; also https://hi-tech.mail.ru/news/111421-sozdana-tehno-kryshka-dlya-skovorodki-ona-filtruet-maslo-i-zamenyaet-vytyazhku/ | High (as a claim) |
| Filters included | one per kit; replacements sold as add-ons; "on Amazon in the future" | [crowdfunding page] FAQ | Kickstarter FAQ | High |
| Filter size, replacement price | Not found | UNVERIFIED | n/a | n/a |
| Battery | **2 x 18650 Li-ion**, removable, included in the kit | [crowdfunding page] FAQ | Kickstarter FAQ | High |
| Charging | Charger / charging dock sold separately as an accessory; USB-C charging "planned for the final product" | [crowdfunding page] FAQ; press | Kickstarter FAQ; Homecrux | High |
| Charge time | "about 20 minutes" / "10 to 20 minutes" | [vendor claim] | Gadgetify; press | Not credible for 18650 cells at safe charge rates; treat as marketing |
| Runtime | Not published | UNVERIFIED | n/a | n/a |
| Materials | "V0-grade fire-resistant materials"; stainless-steel mesh | [crowdfunding page] FAQ | Kickstarter FAQ | Medium (no polymer named) |
| Heat source | stated safe on gas burners | [crowdfunding page] FAQ | Kickstarter FAQ | Medium |
| Cleaning | Campaign copy: handle, mesh and impeller "can be removed and put into the dishwasher". FAQ: keep the handle **out** of the dishwasher because it holds batteries and circuit boards | conflicting [vendor claim]s | HugeBackers copy vs Kickstarter FAQ | The FAQ is the more specific statement |
| Second mode | Stands upright on the handle next to the stove as a small "chimney" hood | [vendor claim] | Yanko Design; Coolthings | High |

**What the spec sheet tells an engineer.** It is a 920 g hand-held centrifugal fan (5,200 RPM class) with a small PP-cotton-plus-carbon cartridge, bolted to a mesh disc. The impeller is user-removable for washing, which means the fan sits in the grease path (grease reaches the wheel). The energy source and control board sit in the handle directly above the cooking plume.

### 2.3 Delivery status and backer sentiment (as of late November 2026)

| Evidence | What it shows | Source |
|---|---|---|
| 1 Aug 2024 Facebook post | "preparation phase for production" two weeks after funding | Facebook page (URL above) |
| Kickstarter project page | 7 updates; "Last updated April 28, 2025". Content of the updates not retrievable | Kickstarter updates tab |
| BackerClub comment thread (June to July 2024) | "adding batteries, filters and all that makes it expensive in the long run"; a request for a washable filter; "Yeah delays for sure" (context unclear, written during the campaign) | https://backerclub.co/projects/2175/oilventworlds-unique-portable-range-hood |
| Search for owner reports ("received", "arrived", "unboxing", "review", "hands-on") | **Nothing found.** The only videos are the campaign's own | YouTube IDs d6FDh5yAyPE, EelC7ctVaZo, gulgTyo77wg (campaign material) |
| Search for retail presence | **No Amazon listing, no official store, no 2025-2026 price found.** The FAQ's promise to sell filters on Amazon has left no trace | search results |
| Search for complaints ("scam", "refund", "never shipped") | **Nothing specific to Oilvent found.** A BBB complaint about an unnamed Kickstarter project surfaced once but refers to a different product (it mentions a book); do not attribute it to Oilvent | https://www.bbb.org/us/ny/brooklyn/profile/crowdfunding/kickstarter-pbc-0121-137092/complaints |
| Independent review or teardown | **None found** | n/a |

**Assessment.** Delivery is UNVERIFIED in both directions. What can be said: 28 months after funding there is no public trace of the product in anyone's kitchen and no retail channel. For a $200k Kickstarter hardware product from a factory-backed creator, shipped units normally leave reviews and marketplace listings within a year [my judgement]. The most likely readings are (a) never shipped, or (b) shipped late and quietly in small numbers. Either way the category has no trusted incumbent, and backers of this category may have been burned once.

**To close this question by hand (5 minutes):** open the updates tab and the comments tab of the Kickstarter page (URLs in section 14) and read the 7 updates and the latest comments.

### 2.4 Is Oilvent the "similar product that raised about $250k without delivering"?

- **Concept match:** yes. It is the only crowdfunded pot-lid-with-fan found in any language.
- **Amount:** verified $205,906, not $250k. A post-campaign pledge manager could have added to it, but that is unknown.
- **"Without delivering":** not confirmed and not refuted (section 2.3).
- **Not AirHood:** AirHood raised $391,642 from 3,153 backers (2 May to 17 Jun 2022, $20,000 goal) [crowdfunding page], shipped, was lab-tested by Consumer Reports and is on general sale. Sources: https://www.kickstarter.com/projects/theairhood/airhoodtm ; https://www.backerkit.com/projects/theairhood/airhoodtm

Use it as a demand signal only: about 2,000 people paid about $100 each for the promise of "a lid that removes cooking fumes", on marketing claims alone, with no test data.

### 2.5 Engineering read-across (my estimates; the airflow/physics workstream should confirm)

**(a) Why an open mesh with a small fan cannot capture the plume.** A generic kitchen thermal-plume correlation of the ASHRAE / VDI 2052 type, Q = 0.005 x q_conv^(1/3) x (z + 1.26 D)^(5/3) in m3/s, with q_conv the convective heat in W, D the pan diameter and z the height above the pan, gives for a 0.30 m pan [my estimate; correlation and constants to be verified by the physics workstream]:

| Convective heat | Plume flow at z = 0.05 m | at z = 0.30 m | at z = 0.60 m |
|---|---|---|---|
| 500 W | 9.7 L/s (20 CFM) | 20.8 L/s (44 CFM) | 38 L/s (81 CFM) |
| 1,000 W | 12.2 L/s (26 CFM) | 26.2 L/s (55 CFM) | 48 L/s (102 CFM) |
| 1,500 W | 13.9 L/s (30 CFM) | 29.9 L/s (63 CFM) | 55 L/s (117 CFM) |

An open device has to move at least the plume flow at its inlet height, and the plume leaves through the whole 38 cm mesh, not just the patch under the handle. An enclosed dome removes the entrainment: the fan then only has to carry away what the food emits and hold an inward velocity at the gaps.

**(b) What Oilvent's "42 dB" implies.** AirHood publishes flow and noise together for its 2 PRO: 46 / 64 / 83 / 96 CFM at 56 / 63 / 69 / 74 dBA [datasheet, vendor's own table]. That is a slope of about 56 dB per decade of flow. A fan of that technology class at 42 dBA would move roughly 46 x 10^(-14/56) = about 26 CFM in free air, and much less through a PP-cotton and carbon cartridge [my estimate; assumes comparable fan technology and measurement distance, which is a large assumption]. So Oilvent's real through-flow is plausibly in the same 5 to 15 CFM band PanHalo is targeting, but applied to an open 38 cm mesh passing a 20 to 60 CFM plume. Its capture fraction on a smoky sear is therefore necessarily low.

**(c) Fan pressure class.** 5,200 RPM on a 70 to 90 mm centrifugal wheel is a tip speed of 19 to 24.5 m/s, good for roughly 150 to 400 Pa shut-off depending on blade type [my estimate, dp about 0.5 x rho x u^2 x psi, psi 0.8 to 1.1]. That is the same pressure class as PanHalo hypothesis H2 (100 to 250 Pa), so the fan size and speed in H3 are consistent with what a shipping-intent competitor chose.

**(d) Energy.** 2 x 18650 is about 18 to 25 Wh [my estimate, 2.5 to 3.5 Ah x 3.6 V each]. No runtime is published.

**(e) Weight benchmark.** Oilvent's total is 920 g. A flat 318 mm (12.5 in) disc weighs about 0.79 kg in 4 mm soda-lime glass, 0.71 kg in 4 mm borosilicate, 0.29 kg in 3 mm polycarbonate, 0.31 kg in 3 mm PPSU and 0.20 kg in 3 mm PMP (TPX); a shallow dome adds roughly 15% [my estimate: area 0.0794 m2 x thickness x density 2500 / 2230 / 1200 / 1290 / 833 kg/m3]. A glass dome alone therefore roughly equals Oilvent's entire product weight. If "weighs too much" is to be fixed, the dome material decision dominates.

### 2.6 Lessons from Oilvent

| Got right | Got wrong or left open |
|---|---|
| Positioning that sells: "pot lid range hood", no installation, renters | "World's first" style claim (prior art from 2002 exists; see section 8) |
| Price ladder: $69-75 early bird against $138 MSRP; $100 average pledge via bundles | Open mesh does not contain smoke; physics does not support the 90% claim |
| Under 1 kg | No airflow, no capture, no particle or odor data published |
| Removable, dishwashable mesh | Fan in the grease path (impeller has to be washed) |
| Three speeds; a second "standing" mode that photographs well | Standing mode is an under-powered open hood (see AirHood results at 5 to 10 times the flow) |
| Fire-rating language (UL94 V0) | Loose 18650 cells plus a separately sold charger; USB-C only "planned" |
| | Thin filter (PP cotton + carbon sponge), 20-30 uses, no price published; backers objected to running cost |
| | Contradictory cleaning instructions (dishwasher-safe handle vs "keep handle out") |
| | No public evidence of fulfilment 28 months on |

---

## 3. Adjacent competitors: open portable / desktop range hoods

These are what a renter buys today instead of PanHalo. They are the best-reviewed evidence of what works and what does not.

### 3.1 Spec comparison

| Product | Airflow | Noise | Mass | Battery / runtime | Filters | Price | Provenance / source |
|---|---|---|---|---|---|---|---|
| AirHood 2 PRO | 46 / 64 / 83 / 96 CFM | 56 / 63 / 69 / 74 dBA | 1.65 kg (3.64 lb) without battery | optional pack 4,500 mAh, 270 g; more than 250 min on lowest, more than 50 min on highest | dishwasher-safe oil filter + charcoal | $199.99 | [datasheet] https://theairhood.com/products/airhood%C2%AE-2-pro-new |
| AirHood 2 (Amazon listing) | 82 CFM | 67 dB | n/a | n/a | dual filter | promo $187 vs $220 list (2024 article) | [vendor claim] https://www.amazon.com/AirHood-Portable-Compact-cooking-filters/dp/B0HGZX7SV5 ; https://mymodernmet.com/airhood2-portable-range-vent/ |
| AirHood Wireless (gen 1) | 42.4 to 75.4 CFM | 60 to 74 dBA | 1.78 kg (3.92 lb) | more than 480 min on lowest | charcoal filter about 100-120 h life | $212 wireless, $157 wired (as tested by Consumer Reports) | [datasheet] https://theairhood.com/products/airhood%C2%AE-wireless-new ; Consumer Reports (URL below) |
| Airthereal RH180B | 106 CFM (180 m3/h) | at or under 60 dB(A) | 1.63 kg (3.59 lb) per manual | 4,000 mAh; up to 5 h low, 3 h medium; 24-26 W | 3-layer incl. carbon; oil cup | not captured | [datasheet] https://manuals.plus/airthereal/rh180b-portable-range-hood-manual ; https://www.amazon.com/Airthereal-Portable-Rechargeable-Collection-RH180B/dp/B0FVLLNGS7 |
| Robam "Dachoo" DEV05 (China) | 3,000 L/min (= 50 L/s = 106 CFM) | 53.5 dB (single review) | n/a | mains | double / triple filter; "90%+" [vendor claim] | not captured | [vendor claim] + [review measurement] https://www.sohu.com/a/1082331156_122645062 . Also quoted: **233 Pa static pressure, 150 mm impeller** |
| Sharper Image Portable Range Hood | 2 speeds, up to 3,500 RPM | n/a | n/a | rechargeable | charcoal + oil; 10 filters $35.99 | not captured | [vendor claim] https://www.sharperimage.com/view/product/Portable+Range+Hood/210498 ; https://sharperimage.com/products/filters-for-portable-range-hood-pack-of-10 |
| Generic rechargeable mini hood | n/a | n/a | n/a | 3,000 mAh, 8 W | carbon cotton | $40.82 | [vendor claim] https://www.walmart.com/ip/Mini-Desktop-Range-Hood-3000mAh-Rechargeable-Smoke-Absorber-for-Kitchen-8W/20291803473 |
| Generic corded desktop hood | 2,600 / 3,600 RPM, 40 W | under 55 dB | n/a | mains | mesh + carbon | about $60-100 across listings (eBay $61.52 and $99.99; Joom 78.23 EUR; a "$90" deal headline) | [vendor claim] marketplace listings |

### 3.2 What independent reviewers found (AirHood)

| Reviewer | Finding | Type | Source |
|---|---|---|---|
| RESTech Today | Air-quality monitor a few feet away, induction hob, unit by an open window: room PM2.5 / VOC reduced by **about 20%**; "not a miracle cure" | [review measurement], informal, single run | https://restechtoday.com/testing-out-airhood-the-portable-cooking-range-ventilation-hood/ |
| Gear Patrol | Lowest speed "didn't seem to do much of anything"; middle speed "some reduction in visible fumes, but not enough"; only the highest worked. "Very loud" on highest. Smoky or smelly meals "would still fill the kitchen with odors, even with the AirHood on its highest setting". Good at grease | [review opinion] | https://www.gearpatrol.com/home/airhood-portable-range-hood-review/ |
| RV Inspiration | Smoke and odor removal "a little disappointing, but certainly better than nothing"; highest setting "probably even louder than my overhead range hood" | [review opinion] | https://rvinspiration.com/kitchen-ideas/airhood-review/ |
| Consumer Reports | Lab test with a smoke machine distributing smoke over a cooktop, plus home use. Reported second-hand as about 4 out of 5 for ventilation on the highest setting. Full article is paywalled | [measured study], details UNVERIFIED | https://www.consumerreports.org/appliances/range-hoods/airhood-portable-range-hood-review-a1158238055/ |
| Gear Style Mag | Not a replacement for a vented hood; reduces airborne grease film | [review opinion] | https://gearstylemag.com/when-you-dont-have-a-range-hood-theres-airhood-a-review/ |

**Reading for PanHalo.** Open units at 46 to 106 CFM and 56 to 74 dBA deliver grease reduction but only partial smoke and odor control. The physics in section 2.5(a) explains why. A sealed dome at one tenth of the flow can beat them on the two things reviewers complain about (smell and noise), provided it is measured and the measurement is published.

---

## 4. Passive odor lids and carbon splatter screens

| Product | What it is | Price | Evidence | Source |
|---|---|---|---|---|
| KitchenAid Gourmet Odor Absorbing Splatter Screen, 13 in | Mesh splatter screen with a carbon fabric layer | $23.95 to $24.99 | America's Test Kitchen: "The filter worked; when we cooked bacon, we were surprised by how little the bacon smell escaped the skillet and permeated the kitchen." Negatives: mesh is "entirely opaque" so testers "couldn't watch for visual cues of doneness"; "the filter will eventually lose its odor-absorbing effectiveness (and the filter cannot be replaced)"; most grease escapes when the screen is lifted to flip food. Amazon UK 4.6 stars from 708 ratings; some owners report no odor benefit; a roundup reports the mesh and carbon can tear or burn | [review opinion] from a test kitchen; [vendor claim] prices | https://www.americastestkitchen.com/equipment_reviews/1618-splatter-screens ; https://www.amazon.com/KitchenAid-Odor-Absorbing-Splatter-Screen/dp/B01BUKSUJQ ; https://www.amazon.co.uk/KitchenAid-KO163OHOBA-Gourmet-Absorbing-Splatter/dp/B087JZ9T5B ; https://oakandrowan.com/best-splatter-screens |
| Farberware Pro 11 in Odor Absorbing Splatter Screen | Same idea | $18.74 | A roundup notes the carbon layer "peels after extended use" | [vendor claim] Walmart listing; roundup |
| Generic odor-absorbing splatter screen (older review) | Carbon fabric sandwiched between two wire-mesh layers | n/a | Describes the construction | https://www.thekitchn.com/the-odorabsorbing-splatter-screen-product-review-195873 |
| Coopers of Stortford odour-absorbing splatter screen (UK) | Same idea | not captured | 4.6 from 15 reviews | https://www.coopersofstortford.co.uk/odour-absorbing-splatter-screen/ |
| **cookvision (B/R/K Germany) Fritaclean lid**, 29 cm for 24-28 cm pans | Solid lid with an integrated stainless-steel "permanent" odor-reducing filter and a condensate gutter; lets steam out so food still crisps | **69.90 EUR**; replacement steel filter **19.90 EUR** | No independent test found; maker says the filter can be reused several times; lid dishwasher-safe with the filter removed | [vendor claim] https://cookvision.com/collections/fritaclean ; https://www.amazon.de/cookvision-Pfannendeckel-Fritaclean-Edelstahlfilter-Kondenswasser-Auffangrinne/dp/B0D2L9JT8M ; https://mylifecare.de/kuecheninnovationen/fritaclean-pfannendeckel/ |
| Enterprise Smoke Deflector Lid (Richard Bognar, sold via C J's Studio) | Passive lid that steers smoke toward an existing hood or downdraft; "patent pending" | not captured | No tests found | https://www.cjbarnard.com/enterprise-smoke-deflector-lid-1 |
| Frywall | Silicone cone that sits inside the pan rim; splatter only | not captured | Passive, no filter | roundup pages |
| Junsheng "Multifunctional Smoke-removing and Odor-eliminating Pot Lid" (China, OEM) | Supplier marketing pages for odor-remover lids; mentions a filter cartridge on a vent port; no fan; no specs | n/a | The maker's own pages concede a lid "cannot neutralize every compound" and that "odor reduction is different from odor destruction" | [vendor claim] https://www.microwave-grill.com/product-category/pot-lid-series/ ; https://www.microwave-grill.com/how-an-odor-eliminating-pot-lid-reduces-kitchen-smoke-and-odors/ |

**Reading for PanHalo.**

1. Containment plus a carbon layer, with no fan at all, already gives a reviewer-noticeable odor reduction. That supports H1 (the enclosure does most of the work) and says the fan's job is moisture removal, searing quality and leak control, not brute capture.
2. A passive glass-and-steel-filter lid sells at 69.90 EUR in Germany. A powered, measured product at $79 is not expensive by comparison.
3. The three recorded failure modes are exactly what V2 must design out: an opaque cover, a non-replaceable saturating carbon layer, and fume escape at the moment of flipping.
4. A cooking-quality point that reviewers care about: with the smell contained and the cover opaque, the cook loses both smell and sight cues for doneness. A clear, fog-free dome is a functional requirement, not styling.

---

## 5. Deep-fryer lids with carbon filters (how well does carbon-in-a-lid work?)

| Product | Claim | Owner / reviewer experience | Filter facts | Source |
|---|---|---|---|---|
| T-fal Odorless / Odor Less FR600D51 (3.5 L, 1,800 W) | "reduce up to **74%** of odors" via an "active filtration system" with a replaceable charcoal filter | Sam's Club: 4.1 / 5 from 103 ratings. Split: "no odor" after three uses in a small room; versus "smells just as bad as every deep fryer I have ever owned"; "not completely odorless, but the smell is mild"; one house "smelling of fryer and fish for a few days". One owner credits the fan | T-fal guidance: change the odour filter "at least after every 20 uses"; a manual summary says metallic charcoal filters last 35 to 50 sessions depending on model; one Amazon reviewer saw performance drop after 3 uses. Prices: 3-pack XA142000 CAD 13.00 to 14.30; single XA142051 CAD 20.40 | [vendor claim] + [review opinion] https://www.samsclub.com/reviews/product/13972565622 ; https://www.influenster.com/reviews/t-fal-odor-less-deep-fryer ; https://www.services.t-fal.ca/en/accessories-store/CHARCOAL-FILTER-XA142000/a/1510002514 ; https://www.services.t-fal.com/accessories-store/Filter-XA142051/a/1510001721 ; https://www.manualslib.com/manual/2021796/T-Fal-Fr600d51.html?page=25 |
| Tefal FR804 OleoClean Pro | Odour filter in lid | Trusted Reviews: "The odour filter helped cut down the smell, but there was still an aroma of frying." Viewing window steamed up | n/a | [review opinion] https://www.trustedreviews.com/reviews/tefal-fr804-oleoclean-pro-deep-fat-fryer |
| Secura fryers (carbon filter lid) | n/a | One owner: lingering smell "about 60 percent less" in a small apartment (anecdote) | Filter lasts about 10 to 15 frying sessions, fewer with fish; 3-pack $12.99 | [review opinion], low confidence; listing URL not captured |
| Generic fryer charcoal filter guidance | n/a | n/a | Designed for roughly 10 hours of frying | https://theappliancesreviews.com/filtration-system-in-a-deep-fryer/ |

Cost per use, computed: T-fal 3-pack is CAD 4.33 to 4.77 per filter, so CAD 0.22 to 0.24 per use at 20 uses; Secura is $4.33 per filter, so $0.29 to $0.43 per session at 10 to 15 sessions [my estimate from the prices above].

**Reading for PanHalo.**

- Even a mass-market brand with a sealed appliance, a fan and a charcoal cartridge only claims "up to 74%", and owners still split between "no odor" and "smells just as bad". Thin carbon plus oil aerosol does not give reliable odor removal. This supports H2: a real granular carbon bed, protected by a grease stage and a fine particulate stage so the carbon is not blinded by oil.
- Small carbon cartridges in grease service last 10 to 50 sessions. Whatever PanHalo ships, design the carbon as a cheap, quick-swap consumable and publish the life honestly.
- A viewing window that steams up is a named complaint. An air-wash flow over the inside of the dome (H5) addresses a documented user annoyance.

---

## 6. Japan, Korea, China and the Xiaomi ecosystem

| Market | What was found | Detail | Source |
|---|---|---|---|
| Japan | **No pan lid with a fan/filter found.** Closest: Yamazen **XGRILL PREMIUM** hot plate with a built-in smoke-suction fan that pulls smoke in at the plate edge and through a filter | Claimed **94% less smoke** than the maker's ordinary hot plate [vendor claim, in-house comparison]; street price about **21,800 JPY** (2022); a later XGRILL promotion 14,800 to 9,873 JPY; reviewers say the fan is audible but does not stop conversation, and smoke is "not zero" | https://www.nikkei.com/article/DGXZQOUC0918H0Z00C22A3000000/ ; https://kaden.watch.impress.co.jp/docs/news/1351252.html ; https://allabout.co.jp/gm/gc/498344/ ; https://www.rentio.jp/matome/2023/08/xgrill-premium-review/ |
| Japan | Thanko "meat and fish W grill" S-SLG21W | No fan; water-tray smoke suppression; 6,980 JPY | https://akiba-pc.watch.impress.co.jp/docs/news/news/1401000.html |
| Japan | Table-top rechargeable hoods | Mostly a few thousand yen to the low 10,000s; example 2,400 mAh, over 2 h runtime; list 14,680 JPY discounted to 4,380 JPY | https://food.biglobe.ne.jp/rankings/23504/ |
| Korea | **No lid with a fan found.** Wadiz hosts passive universal "multi-lids" for 16 to 30 cm cookware that advertise splatter and smell prevention | Passive only | https://www.wadiz.kr/web/campaign/detail/123221 ; https://www.wadiz.kr/web/campaign/detail/52284 |
| Korea | Utility model KR20100008920U: odor-removal filter for a pot lid using natural materials (eggshell, charcoal powder, lemon peel) | Published 13 Sep 2010 | https://patents.google.com/patent/KR20100008920U/ |
| China | **No lid-type fan product found on the open web.** Desktop hoods are an established category, for example Robam's "Dachoo" DEV05 (3,000 L/min, 233 Pa, 150 mm impeller) | Robam also holds a utility model titled "portable range hood" | https://www.sohu.com/a/1082331156_122645062 ; https://i.ifeng.com/c/8wQSfsD9dAZ |
| China | Old utility models: CN2430919Y "fume-exhausting pot lid" (lid with side door, vent pipe and micro exhaust fan ducting outdoors, filed 2000); CN203539129U and CN205041234U passive anti-fume / anti-splatter lids | Expired or passive | https://patents.google.com/patent/CN2430919Y/zh ; https://patents.google.com/patent/CN203539129U/zh ; https://patents.google.com/patent/CN205041234U/zh |
| Xiaomi ecosystem | **No pot-lid or desktop fume product found.** Only the full-size Mijia Smart Range Hood 3 (European style), 1,499 CNY (about $220), Aug 2026 | Not comparable | https://www.gizmochina.com/2026/08/14/xiaomi-launches-new-european-style-smart-hood-with-self-cleaning-impeller/ |

Caveat: the search tool is US-centred. A native search of Taobao, JD, Douyin, Xiaohongshu, Coupang and Rakuten for the Chinese, Korean and Japanese terms listed in section 14 is still worth 30 minutes of someone's time, because a factory "Oilvent" (the product is almost certainly Chinese-made) may be sold domestically under another name.

---

## 7. Design concepts (no shipping product)

| Concept | Year | Designer / origin | Idea | Source |
|---|---|---|---|---|
| "Saucepan Lid with a Built-in Chimney" | 2024 | Yanko Design article | **This is Oilvent.** The article quotes "starts at $69, and ships globally" and "as many as 4 different layers" of filtration | https://www.yankodesign.com/2024/06/21/this-saucepan-lid-with-a-built-in-chimney-to-filter-fumes-might-be-the-most-brilliant-idea-of-the-decade/ |
| Purifi Pan ("Non-aromatic Cooking?") | 2012 | Hong Ying Guo | Electronic purifying element clipped onto the pan rim, replacing the hood | https://www.yankodesign.com/2012/06/20/non-aromatic-cooking/ |
| Portable Kitchen Hood ("Kitchen fumes, begone!") | 2017 | Maxime Augay | Bridge-shaped hood placed across a hob; stainless grease mesh + activated charcoal | https://www.yankodesign.com/2017/12/07/kitchen-fumes-begone/ |
| Kokair Cooking Curifier | 2022 | Hong-Ta Shen, Yan-Ton Chen, Tsung-Yu Wu, Yu-Ting Chang (Ming-Chi University of Technology, Taiwan); Golden Pin Design Award | Tubular countertop unit; internal fan cyclone spins oil into a removable cup, then **HEPA** | https://www.yankodesign.com/2022/08/29/this-simplified-cooking-curifier-absorbs-oil-fumes-for-easy-desktop-cooking/ ; https://www.goldenpin.org.tw/en/winners/720 |
| "Genius saucepan lid sits vertically" | Sep 2026 | Gresland Benc cast cookware | Unrelated: a lid that parks upright; no fume handling | https://www.yankodesign.com/2026/09/16/genius-saucepan-lid-design-sits-vertically-on-your-kitchen-counter-while-you-cook/ |

Design-language note: every one of these is a soft, single-volume form in white, grey or matte black with one accent ring. None shows a clear dome with a compact central "puck". That silhouette is unclaimed visual territory.

---

## 8. Patent landscape and freedom-to-operate flags

Not legal advice. Claim language was **not** retrievable for most documents (section 0.1); "what it covers" below is from abstracts and search extracts unless marked. Status labels are as shown by Google Patents in search results and must be re-checked in USPTO Patent Center / Espacenet.

### 8.1 Documents found

| # | Number | Title | Applicant / inventor | Priority / filing | Status | What it discloses or claims | Relevance to PanHalo |
|---|---|---|---|---|---|---|---|
| 1 | **US 6,997,975 B2** (pub. US 2004/0069154 A1) | Universal pan lid absorbing and filtering steam and smell | Roberto Stefanoni (individual, Italy) | IT utility model MI2002U000406, 30 Aug 2002; US filed 20 Aug 2003; granted 14 Feb 2006 | **Expired** (fee-related; 20-year term also ended Aug 2023) | Claim 1 (from the publication, paraphrased): a universal pan lid with a pan-covering flat and a holding knob, with a filtering and purifying filter housed in a chamber inside the knob that communicates with a central opening in the flat. Dependent claims: **battery-operated suction fan inside the knob**; filter that changes colour at saturation; coconut activated charcoal (granules between two cloth layers); flat of fire-resistant **tempered glass**, transparent; concentric steps to fit several pan diameters; knob made of two half-shells for filter access | **Enabling prior art.** The core PanHalo architecture is in the public domain. Free to practise; not patentable as a broad concept |
| 2 | **US 12,185,869 B2** (pub. US 2022/0151429 A1) | Cooking vessel lid and fan system | Leah Harris (individual) | Filed 16 Nov 2020; granted 7 Jan 2025 | **In force** (presumed; first maintenance fee not yet due) | Specification: lid for pots, pans and casseroles with an internal fan near the centre below the handle that draws air away from the vessel interior, a vent system, an internal power source, a power switch and a handle, to cool food quickly; optional thermometer; kit. **Claims not retrieved** | **Highest-priority FTO item.** Structure overlaps (centre fan in a lid drawing air out, battery, switch, vents). The claims must have been narrowed over Stefanoni to be granted; an attorney needs to read them |
| 3 | US 2024/0268600 A1 | A lid for a pan or vessel to direct cooking smoke and odor into a kitchen exhaust system | Probably Richard Bognar (link unconfirmed) | Published 15 Aug 2024 | Pending application | Passive lid that steers fumes to an overhead or downdraft hood | Low to medium. Check claim breadth on "lid with directed outlet" |
| 4 | US 8,944,043 B2 (pub. US 2011/0155117 A1) | Heating cooker operable to deodorize/desmoke | NUC Electronics Co Ltd (Korea) | PCT/KR2009/001477; filed 23 Mar 2009; granted 3 Feb 2015 | Expired (fee-related) | Cooker with a ventilation chamber; background describes a deodorizing filter in the lid as known art with "limited capability" | Prior art that lid filters alone are weak |
| 5 | US 7,069,838 B2 | Catalytic converter for food cooking appliances | Believed to be SEB (Tefal / T-fal); assignee not confirmed in what I could read | early 2000s (not confirmed) | Expired by age (to confirm) | Catalytic odor treatment mounted in a fryer lid | Background only |
| 6 | US 6,851,351 B2 | Cooking appliance having a lid that is separable from the filter device | SEB S.A. | Priority 2 Feb 2001; granted 8 Feb 2005 | Expired by term | Fryer with odor-treatment means associated with the lid; lid separable from the filter for washing | Prior art for "electronics/filter module detaches so the lid can be washed" |
| 7 | EP 0 148 884 (A1 1985, B1 23 Mar 1988) | Fire-resistant, fat-, vapour- and smell-retaining lid | Not captured | about 1983-84 | Expired | Lid for cooking and roasting vessels with a handle and an **interchangeable filter device** | Prior art for replaceable filter in a lid |
| 8 | EP 0 185 969 A1 | Utensil for covering a cooking pan to be used to filter the rising steam | Karl Fichter | Priority 13 Dec 1984 | Expired | Filter utensil placed on a frying pan or saucepan | Prior art |
| 9 | US 8,192,537 B2 | Method and apparatus for odor control using panels of activated carbon cloth | Thaddeus Alemao | Priority 20 Jan 2005; filed 28 Nov 2005; granted 5 Jun 2012 | Shown as "Expired - Lifetime" (confirm; term adjustment possible) | Activated-carbon-cloth panel on a splatter-screen frame capturing the cooking vapour plume (possibly related to the retail carbon splatter screens; link not confirmed) | Low. Relevant only if V2 uses a carbon-cloth panel in a screen-type frame; confirm expiry date |
| 10 | CN 2430919 Y | Fume-exhausting pot lid | Zhang Jian (individual) | Filed 20 Jun 2000; granted 23 May 2001 | Expired (2010) | Pot lid with side door, vent pipe and micro exhaust fan ducting fumes outdoors | Prior art: fan on a pot lid, year 2000 |
| 11 | WO 01/26518 A1 | Overflow prevention pan with a blower fan | Wenming Hong | PCT/CN2000/000217; priority 12 Oct 1999 | Ceased | Pan with a blower and air duct at the lid edge; fan may be in the lid interlayer | Prior art: fan in a lid |
| 12 | KR 20100008920 U (related KR 200453825 Y1, filed 3 Mar 2009) | Odor-removal filter for a pot lid using natural materials | Not captured | 2009 | Utility model; expired by age | Filter mounted in a pot lid with a smoke-collecting groove | Prior art |
| 13 | US 9,492,030 B2 / EP 2 430 957 A1 | Cooking pan provided with exhaust device | Korean origin | 2009 | To check | Pan with an exhaust pipe from the interior | Low |
| 14 | US 12,042,092 B2 | Smoke evacuating fryer | Not captured | Not captured | Presumed in force | Appliance, not a lid; details not retrieved | Low; check |
| 15 | US 12,446,729 B2 | Multi-layer cooking lid | Not captured | Issued 21 Oct 2025 | In force | Surfaced in results; content not retrieved | Unknown; check |
| 16 | SharkNinja "Cooking device and components thereof" family (US 10,682,011 B2; US 11,089,902 B2; US 11,089,903 B2; US 11,278,151 B2; EP 3 624 654) and US 11,617,467 "Combined air fryer and slow cooker lid" | Air-fryer lids | Believed SharkNinja for the "Cooking device" family (assignee not confirmed in what I could read); others | 2017 onward | In force | Lids containing a fan **and a heating element** for air frying | Low: PanHalo has no heater. Listed because they are active "lid with a fan" patents held by large appliance companies |
| 17 | US 4,091,956; US 5,531,354; US 2,664,169; US 2,587,773 | Splatter-proof and vented lids | various | 1950s-1990s | Expired | Passive vented and grease-absorbing lids | Background |
| 18 | CN 221122322 U (appl. 202322518878.1) | Air-inlet extension structure for a portable range hood | Not captured | 2023 | In force (utility model) | Desktop hood with oil cup and adjustable inlet | Low; China only |
| 19 | USD 984,737 | "Smoke lid" design | Digital Distillery LLC | n/a | In force | Cocktail-smoking lid; unrelated product | Name-collision only |

Sources: https://patents.google.com/patent/US6997975 ; https://patents.google.com/patent/US20040069154A1/en ; https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/6997975 ; https://patents.google.com/patent/US12185869 ; https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/12185869 ; https://patents.google.com/patent/US8944043B2/en ; https://patents.google.com/patent/US7069838B2/en ; https://patents.google.com/patent/US6851351B2 ; https://patents.google.com/patent/EP0148884A1/en ; https://patents.google.com/patent/EP0185969A1/en ; https://patents.google.com/patent/US8192537B2/en ; https://patents.google.com/patent/CN2430919Y/zh ; https://patents.google.com/patent/WO2001026518A1/en ; https://patents.google.com/patent/KR20100008920U/ ; https://data.epo.org/gpi/EP2430957A1 ; https://patents.justia.com/patent/12042092 ; https://patents.justia.com/patent/12446729 ; https://patents.justia.com/patent/11617467 ; https://patents.google.com/patent/US10682011B2/en ; https://patents.google.com/patent/US4091956 ; https://patents.justia.com/patent/D984737 ; class listing https://patents.justia.com/patents-by-us-classification/126/299C

### 8.2 What was not found

- **No patent or application could be tied to Oilvent or its maker.** Chinese-language keyword searches returned only unrelated hood patents. A factory that tooled this product very likely holds Chinese utility-model and design registrations, and possibly a US design patent. This needs a proper database search by applicant and by image.
- No AirHood utility patent surfaced (not searched in depth).
- No published application from 2022-2026 was found for "sealed transparent dome + central pull-through filter module + radial exhaust + make-up-air ring". That is a search-tool limitation as much as a finding.

### 8.3 Triage for the attorney

| Priority | Action | Why |
|---|---|---|
| 1 | Read the independent claims of **US 12,185,869 B2** and its file history | Only in-force document found whose structure resembles PanHalo. Stefanoni (expired, 2002) discloses a battery fan in a lid knob with a filter, which bounds how broadly it can validly read |
| 2 | Applicant and image search for Oilvent's maker in CNIPA, USPTO design, EUIPO design | Unknown registrations from the one direct competitor |
| 3 | Classification sweep: CPC A47J 36/38 (withdrawing cooking vapours from cooking utensils), A47J 37/10 (frying-pan lids and accessories), F24C 15/20 (removing cooking fumes), US class 126/299C (splatter shields), 2019 onward | Recent filings my keyword searches could not reach |
| 4 | Read US 2024/0268600 A1, US 12,446,729 B2 and US 12,042,092 B2 | Titles are adjacent; contents not retrieved |
| 5 | Confirm expiry of US 8,192,537 B2 if any carbon-cloth panel is used | Possible term adjustment |

### 8.4 What PanHalo can and cannot protect (engineer's view)

- **Cannot:** "a lid with a filter and a battery fan in the knob", "transparent tempered lid with central opening", "activated carbon in a lid", "saturation indicator", "replaceable filter in a lid", "module separable from the lid for washing". All have decades-old prior art (rows 1, 6, 7, 8, 10).
- **Possibly can, if novel in detail:** the make-up-air path (inlet slots in the module mounting ring that wash the inside of the dome), the 360-degree radial exhaust that also cools the module, a staged cartridge format with a specific sealing scheme, lift-to-flip detection that boosts the fan, a cell-in-handle thermal layout with cut-off, and the product's appearance (design patent).
- **Sequence:** file a US provisional on the specific air path and cartridge before any public disclosure of V2 (landing-page renders count as disclosure), and file the trademark for the name.
- **Disclosure clock already running for V1.** The project history shows a public landing page with prototype imagery since about March 2026. In the US an inventor's own disclosure starts a one-year grace period; most other countries have no grace period at all. Whatever that page showed of V1 should be treated as already disclosed (US filing window closing about March 2027; foreign rights for those features probably gone). Features that exist only in V2 are still clean, which is one more reason not to show V2 renders publicly before a provisional is on file. Have the attorney confirm what the page showed and when.
- **Never say "world's first" or "patented".** Row 1 disproves the first; the second is untrue until grant.

---

## 9. What the field got right and wrong

| Theme | Right | Wrong | Evidence |
|---|---|---|---|
| Capture principle | Containing the pan works even with no fan (carbon splatter screens) | Open devices next to or above the pan need 50 to 100+ CFM and still leak smell; an open mesh "lid" is the worst of both | Sections 3.2, 4, 2.5 |
| Proof | AirHood publishes a flow-and-noise table and was lab-tested | Oilvent publishes no airflow and an unsourced "90% vs 75%"; T-fal's "up to 74%" is contradicted by many owners | Sections 2.2, 3.1, 5 |
| Filtration | Washable grease stage first (AirHood, Robam); cyclone + HEPA in the Kokair concept | Thin carbon cloth, carbon sponge and PP cotton saturate in 10 to 50 uses; KitchenAid's carbon is not replaceable | Sections 4, 5 |
| Fan placement | Removable, washable wetted parts | Oilvent's impeller sits in the grease path and must be washed | Section 2.2 |
| Noise | Sub-50 dB claims sell | Real open hoods are 56 to 74 dBA; "very loud" is the top complaint | Section 3 |
| Power | Li-ion in the handle is accepted by buyers; 3,000-4,500 mAh gives hours at low speed | Loose 18650s and a charger sold separately; incredible charge-time claims | Sections 2.2, 3.1 |
| Visibility | Clear lids let cooks judge doneness | Opaque carbon mesh; steamed-up fryer windows | Sections 4, 5 |
| Cleaning | Dishwasher-safe mesh and lid; electronics module that separates (SEB patent, Fritaclean) | Contradictory dishwasher guidance; electronics in the washable part | Sections 2.2, 8 |
| Running cost | Cheap carbon multipacks ($4-5 per filter) | Unpublished filter prices; "expensive in the long run" backer objection | Sections 2.3, 5 |
| Trust | AirHood shipped, got reviewed, built a line | Oilvent: no visible fulfilment in 28 months | Sections 2.3, 2.4 |
| Price | $69-79 entry tier draws thousands of backers; passive lid sells at 69.90 EUR | $138 "MSRP" anchors that no one ever paid | Sections 2.1, 4 |

---

## 10. Where PanHalo can differentiate, and the numbers V2 should beat

### 10.1 Differentiators, ranked by how hard they are to copy

1. **Sealed clear dome with controlled inlets** instead of mesh or an open hood. This is the physics advantage; everything else follows from it.
2. **Published, third-party-style measurements**: through-flow at the operating point, capture fraction with a visible-smoke and a PM2.5 method, particle and TVOC reduction, dBA at 1 m, runtime, filter life. No competitor in the lid category publishes any of these.
3. **Real staged filtration** (washable stainless grease mesh, pleated fine particulate stage, granular carbon bed) with the **fan downstream** so the fan never needs washing.
4. **Quiet**: because the flow requirement is roughly one tenth of an open hood's.
5. **Fog-free visibility** via an air-wash flow on the inside of the dome.
6. **One-cell USB-C module** that lifts off, so the dome and grease mesh go in the dishwasher with no ambiguity.
7. **Honest consumables**: a published filter price and life, washable first stage, optional subscription.
8. **Delivery credibility**: working units on video with instruments in frame, a pilot batch before the campaign, a production-realistic goal rather than a $1,000 one.

### 10.2 Benchmarks to beat

| Metric | Competitor benchmark | Suggested V2 target | Basis |
|---|---|---|---|
| Total mass | Oilvent 920 g [vendor claim] | at or under about 900 g with the dome; module at or under about 350 g | Section 2.5(e): dome material decides this |
| Noise | Oilvent "42 dB" (unqualified); AirHood 56 dBA at its lowest speed [datasheet] | at or under 45 dBA at 1 m on the normal speed, stated with distance and weighting | Section 3.1 |
| Through-flow | Oilvent unpublished; open hoods 46-106 CFM | 3-6 L/s (6-13 CFM) **measured through the loaded filter**, published | H1; section 2.5 |
| Odor claim | T-fal "up to 74%" [vendor claim] | A measured TVOC or odor-panel reduction with method stated; no "odorless" | Section 5 |
| Filter life | Oilvent 20-30 uses; T-fal 20 uses; Secura 10-15 | at least 30 cooks per carbon stage; grease stage washable indefinitely | Sections 2.2, 5 |
| Filter cost | T-fal about CAD 4.5 per filter; Secura $4.33; Fritaclean 19.90 EUR | at or under $10-12 per replacement set; at or under about $0.35 per cook | Section 5 |
| Charging | Oilvent external charger, extra $19 | USB-C on the module, charger not required | Section 2.2 |
| Pan range | Oilvent 20-38 cm | 8 to 12.5 in (20-32 cm) stated exactly | Project brief |
| Price | Oilvent $69-75 EB, $138 MSRP; Fritaclean 69.90 EUR; AirHood $157-212 | $79 retail holds; $89-99 is defensible with published proof | Section 11 |

### 10.3 Product ideas prompted by competitor failures

- **Flip moment.** ATK observed that most grease escapes when the screen is lifted to flip. Consider a lift sensor (tilt or reed switch) that boosts the fan for a few seconds, and a handle position that lets the dome be tilted away from the user.
- **Stand / "chimney" mode.** Oilvent's second mode is its weakest physically. The founder had parked a similar idea; the AirHood data say keep it parked for V2.
- **Smell and sight cues.** With odor contained, the cook relies on sight. Keep the dome clear and consider a simple timer or pan-temperature hint later; not for V2.

---

## 11. Pricing anchors

### 11.1 Product price ladder

| Tier | Product | Price | Provenance |
|---|---|---|---|
| Passive | Farberware Pro odor-absorbing splatter screen 11 in | $18.74 | [vendor claim] Walmart |
| Passive | KitchenAid odor-absorbing splatter screen 13 in | $23.95-24.99 | [vendor claim] Walmart Business; ATK listing |
| Generic powered | Rechargeable mini desktop hood, 3,000 mAh, 8 W | $40.82 | [vendor claim] Walmart |
| Generic powered | Corded and rechargeable desktop hoods | about $60-100 | [vendor claim] marketplace listings |
| **Lid, powered** | **Oilvent** | **$69 SEB / $75 EB / $138 MSRP; average pledge $100.25** | [crowdfunding page] |
| Lid, passive premium | cookvision Fritaclean | 69.90 EUR (+ 19.90 EUR filter) | [vendor claim] |
| **PanHalo target** | | **$79 (launch tiers $49 / $69)** | project brief |
| Table grill with suction | Yamazen XGRILL PREMIUM | about 21,800 JPY | [vendor claim] via Nikkei |
| Branded portable hood | AirHood wired / wireless | $157 / $212 | Consumer Reports as-tested prices |
| Branded portable hood | AirHood 2 PRO | $199.99 | [vendor claim] |

Reading: $79 sits just above the only direct competitor's early-bird price, below its MSRP, at parity with a passive German lid, and at 40 to 50% of the branded open hoods that reviewers find underwhelming. The founder's willingness to add $10 for quality is well inside the bracket. A $49 launch tier is below Oilvent's cheapest tier and is probably unnecessary; $59 / $69 / $79 with a filter bundle would still undercut it.

### 11.2 Consumables

| Product | Consumable | Price | Life | Cost per use |
|---|---|---|---|---|
| Oilvent | PP cotton + carbon cartridge | not published | 20-30 uses [vendor claim] | unknown |
| T-fal FR600D51 | Charcoal filter 3-pack XA142000 | CAD 13.00-14.30 | "at least every 20 uses" | CAD 0.22-0.24 [my estimate] |
| Secura fryer | Carbon filter 3-pack | $12.99 | 10-15 sessions | $0.29-0.43 [my estimate] |
| Sharper Image hood | Filter 10-pack | $35.99 | not stated | $3.60 per filter |
| AirHood | Charcoal filter | not captured | about 100-120 h | unknown |
| cookvision Fritaclean | Stainless filter | 19.90 EUR | reusable "several times" | n/a |

### 11.3 Crowdfunding comparables

| Campaign | Raised | Backers | Goal | Days | Average pledge | Outcome |
|---|---|---|---|---|---|---|
| Oilvent (2024) | $205,906 | 2,054 | $1,000 | 35 | $100.25 | Fulfilment unverified |
| AirHood (2022) | $391,642 | 3,153 | $20,000 | 45 | $124.21 | Shipped; product line continues |

Planning anchor, not a forecast: this category has twice pulled 2,000 to 3,000 backers at about $100 to $125 per backer. Average pledge exceeds the entry price in both, which means bundles (extra filters, second unit) carry real revenue.

---

## 12. Claims to avoid, and the claims worth earning

| Avoid | Why | Say instead (only once measured) |
|---|---|---|
| "World's first" / "the first smoke-capturing lid" | Stefanoni patent (2002) and Oilvent (2024) | "A sealed, clear lid that filters at the pan" |
| "Smokeless", "odorless", "eliminates 100%" | T-fal claims only "up to 74%" and still draws "smells just as bad" reviews; unsubstantiated absolute claims invite regulator and platform trouble | "Reduced airborne particles by X% in our test (method, pan, food, room size)" |
| "Replaces your range hood" | Filters do not remove CO, NO2 or other combustion gases; reviewers explicitly reject this for AirHood | "For kitchens where the hood is weak or missing. Keep normal ventilation, especially with gas" |
| "90% grease removal vs 75% for range hoods" style comparisons | Unsourced in Oilvent's material | Publish your own before/after with instruments in frame |
| "HEPA" or "H13" | Only true if the installed, sealed assembly meets the class, not just the media | "Fine-particle filter (media rated ...)" until tested as built |
| A bare dB number | Oilvent's "42 dB" has no distance or weighting; reviewers measure and compare | "NN dBA at 1 m on Normal" |
| "Charges in 10-20 minutes" | Not credible for a Li-ion cell at safe rates | State real 0-100% time and runtime per speed |
| "Dishwasher-safe" for the whole product | Oilvent contradicted itself on this | "Dome and grease mesh are dishwasher-safe; the power module wipes clean" |
| "Fireproof", "V0" | Only with UL 94 documentation for the actual resin and thickness | Name the material and rating once you have the certificate |
| "Food-safe", "BPA-free" | Needs supplier declarations or test reports for each food-zone material | State the specific compliance once documents are in hand |
| "Fits all pans" | Oilvent states 20-38 cm exactly | "Fits 8 to 12.5 inch pans" |
| "Patented" / "patent pending" | Untrue until filed or granted | "Patent pending" only after a filing |
| Health claims (asthma, cancer risk, "protects your lungs") | Medical-style claims need a much higher standard of evidence | Stick to measured particle and odor reduction |

---

## 13. Verdicts on the working hypotheses (only where this topic has evidence)

| Hypothesis | Verdict | Evidence from this workstream |
|---|---|---|
| **H1** Enclosed dome needs only about 3-6 L/s | **Supported indirectly; not measured by anyone** | Open hoods at 46-106 CFM still leak smell (section 3.2). A passive enclosed carbon screen with zero fan flow gave a noticeable odor reduction (section 4). Stefanoni's 2002 lid assumed a small battery fan in the knob. Plume arithmetic shows why open devices need 20-60+ CFM and an enclosure does not (section 2.5). No competitor publishes a through-flow number for a lid, so 3-6 L/s is neither confirmed nor contradicted. PanHalo must measure it |
| **H2** Staged stack: grease mesh, pleated fine filter, granular carbon bed, fan last, about 100-250 Pa | **Supported directionally** | Every competitor's thin carbon (cloth, sponge, small cartridge) saturates in 10-50 uses and gets mixed odor reviews (sections 4, 5). Nobody in the lid category uses a fine particulate stage or a real carbon bed; only a student concept uses HEPA. Oilvent's fan-in-grease-path forces impeller washing, which argues for fan-last. A consumer desktop hood quotes 233 Pa static, and 5,200 RPM on a 70-90 mm wheel implies 150-400 Pa, so the pressure class is realistic. No competitor pressure-drop data exist for a lid stack |
| **H3** 60-100 mm centrifugal fan, 2-5 W, quiet | **Plausible and consistent with the only direct competitor** | Oilvent: centrifugal, up to 5,200 RPM, in a handle, claimed 42 dB. AirHood's own table shows noise falls about 56 dB per decade of flow, so a tenth of the flow is far quieter. No teardown data on wheel type or motor power |
| **H4** Single Li-ion cell, USB-C, boost, in the handle, thermal cut-off | **Supported by category practice** | Oilvent uses 2 x 18650 in the handle; portable hoods use 2,400-4,500 mAh packs for hours at low speed. Oilvent's separate charger and "USB-C planned" show integrated USB-C is a gap to fill. No competitor documents thermal protection; that remains PanHalo's own engineering question |
| **H5** Dome with one centre hole; make-up air through the module ring (air-wash) | **Supported; the make-up-air detail is untouched by prior art found** | The one-centre-opening tempered-glass lid with a knob module is public domain since the 2002 patent (also consistent with the glass supplier's advice against a ring of holes). Opaque covers and steamed windows are documented complaints, which air-wash addresses. No prior art found on the make-up-air path itself |
| **H6** Hot-side materials: PPS / PA66-GF / PBT-GF / phenolic / stainless; silicone gaskets | **Weakly supported** | Oilvent advertises UL 94 V0-grade plastics and a stainless mesh and says it is safe over gas; old lid patents specify "fire-resistant" and "burn-proof" knobs. No competitor names a resin |

---

## 14. Open questions and exact follow-ups

| # | Question | How to close it |
|---|---|---|
| 1 | Did Oilvent ship? What do backers say? | Open by hand: https://www.kickstarter.com/projects/1429551207/a-groundbreaking-kitchen-product-crafted-for-your-well-bein/posts and the same URL ending in `/comments`. Read the 7 updates (latest about 28 Apr 2025) and the newest 50 comments |
| 2 | Oilvent estimated delivery date, reward tiers, filter price | Same project, `/rewards` tab |
| 3 | Oilvent airflow, runtime, module size, filter size | Only a purchased unit or the campaign page graphics can answer. If a unit can be bought anywhere (check Taobao / AliExpress image search with the campaign photos), buy one and tear it down |
| 4 | Claim scope of US 12,185,869 B2 | Attorney reads https://patents.google.com/patent/US12185869 and the file wrapper |
| 5 | Oilvent maker's Chinese utility models and design registrations; any US design patent | CNIPA / Google Patents search by applicant once the legal entity is known (it will be on the Kickstarter creator profile), plus image search |
| 6 | Recent filings in CPC A47J 36/38, A47J 37/10, F24C 15/20 (2019 onward) | Classification search on Google Patents or Espacenet |
| 7 | Is a lid-with-fan sold domestically in China, Korea or Japan? | Native marketplace searches: "锅盖 吸油烟 风扇", "无烟锅盖 充电", "锅盖式 油烟机"; "냄비 뚜껑 후드 팬", "연기 흡입 뚜껑"; "フライパン 蓋 吸煙 ファン", "無煙 蓋 フィルター" |
| 8 | Consumer Reports' AirHood method and scores | Needs a CR membership; the smoke-machine protocol is a useful template for PanHalo's own test |
| 9 | T-fal Odorless: is there a fan in the lid, what is the carbon mass? | Download the FR600D51 manual; buy a filter 3-pack (about CAD 14) and weigh the carbon |
| 10 | Trademark clearance for "PanHalo" | Not searched in this workstream |
| 11 | Contents of CN103277823B (enclosed anti-fume-diffusion device) and CN2329286Y (anti-fume wok lid) | Surfaced in the last search before the budget ran out; not reviewed |

**Suggested benchmark purchases (cheap, fast, informative):**

| Item | Why | Approx. price |
|---|---|---|
| KitchenAid Odor Absorbing Splatter Screen 13 in | Passive baseline for odor and splatter tests; weigh and section the carbon layer | $24-25 |
| T-fal charcoal filters for FR600D51 (3-pack) | Reference small carbon cartridge: mass, pressure drop, saturation behaviour | about CAD 14 |
| A generic rechargeable mini desktop hood (3,000 mAh, 8 W) | Teardown for fan, cell, charger and board cost benchmarks at the $40 price point | about $41 |
| AirHood (any generation, used is fine) | Noise and flow reference with a published table to check your test rig against | $157-212 new |

---

## 15. Source list

**Oilvent**
- Kickstarter project: https://www.kickstarter.com/projects/1429551207/a-groundbreaking-kitchen-product-crafted-for-your-well-bein
- Kickstarter FAQ: https://www.kickstarter.com/projects/1429551207/a-groundbreaking-kitchen-product-crafted-for-your-well-bein/faqs
- Kickstarter updates: https://www.kickstarter.com/projects/1429551207/a-groundbreaking-kitchen-product-crafted-for-your-well-bein/posts
- Kickstarter rewards: https://www.kickstarter.com/projects/1429551207/a-groundbreaking-kitchen-product-crafted-for-your-well-bein/rewards
- BackerKit tracker: https://www.backerkit.com/projects/1429551207/a-groundbreaking-kitchen-product-crafted-for-your-well-bein
- Kicktraq: https://www.kicktraq.com/projects/1429551207/a-groundbreaking-kitchen-product-crafted-for-your-well-bein/
- Homecrux: https://www.homecrux.com/oilvent-worlds-first-pot-lid-range-hood/260231/
- Trend Hunter: https://www.trendhunter.com/trends/oilvent
- Coolthings: https://www.coolthings.com/oilvent-portable-range-hood-and-oil-splatter-guard/
- Yanko Design: https://www.yankodesign.com/2024/06/21/this-saucepan-lid-with-a-built-in-chimney-to-filter-fumes-might-be-the-most-brilliant-idea-of-the-decade/
- Gadgetify: https://www.gadgetify.com/oilvent/
- HugeBackers: https://hugebackers.com/oilvent%EF%BC%9Aworlds-unique-portable-range-hood/
- BackerCrew: https://backercrew.com/oilvent%EF%BC%9Aworlds-unique-portable-range-hood/
- BackerClub: https://backerclub.co/projects/2175/oilventworlds-unique-portable-range-hood
- Backerglow: https://www.backerglow.com/blogs/popular/oilvent-worlds-unique-portable-range-hood-1
- Worldkings: https://worldkings.org/news/world-value-academy/introducing-oilvent-the-revolutionary-portable-range-hood-transforming-kitchen-ventilation
- Facebook: https://www.facebook.com/p/Oilvent-61550574443402/
- hi-tech.mail.ru: https://hi-tech.mail.ru/news/111421-sozdana-tehno-kryshka-dlya-skovorodki-ona-filtruet-maslo-i-zamenyaet-vytyazhku/

**AirHood and portable hoods**
- https://www.kickstarter.com/projects/theairhood/airhoodtm ; https://www.kickstarter.com/projects/theairhood/airhoodtm/faqs
- https://www.backerkit.com/projects/theairhood/airhoodtm
- https://theairhood.com/products/airhood%C2%AE-2-pro-new ; https://theairhood.com/products/airhood%C2%AE-wireless-new
- https://www.amazon.com/AirHood-Portable-Compact-cooking-filters/dp/B0HGZX7SV5
- https://www.consumerreports.org/appliances/range-hoods/airhood-portable-range-hood-review-a1158238055/
- https://www.gearpatrol.com/home/airhood-portable-range-hood-review/
- https://rvinspiration.com/kitchen-ideas/airhood-review/
- https://restechtoday.com/testing-out-airhood-the-portable-cooking-range-ventilation-hood/
- https://gearstylemag.com/when-you-dont-have-a-range-hood-theres-airhood-a-review/
- https://mymodernmet.com/airhood2-portable-range-vent/ ; https://newatlas.com/around-the-home/airhood-portable-range-hood/
- https://manuals.plus/airthereal/rh180b-portable-range-hood-manual ; https://www.amazon.com/Airthereal-Portable-Rechargeable-Collection-RH180B/dp/B0FVLLNGS7 ; https://airthereal.com/products/rh180b-portable-desktop-range-hood-battery-powered-option-european-version
- https://www.sharperimage.com/view/product/Portable+Range+Hood/210498 ; https://sharperimage.com/products/filters-for-portable-range-hood-pack-of-10
- https://www.walmart.com/ip/Mini-Desktop-Range-Hood-3000mAh-Rechargeable-Smoke-Absorber-for-Kitchen-8W/20291803473
- https://www.sohu.com/a/1082331156_122645062 ; https://post.smzdm.com/p/aovn4k87/

**Passive lids, splatter screens, fryers**
- https://www.americastestkitchen.com/equipment_reviews/1618-splatter-screens
- https://www.amazon.com/KitchenAid-Odor-Absorbing-Splatter-Screen/dp/B01BUKSUJQ ; https://www.amazon.co.uk/KitchenAid-KO163OHOBA-Gourmet-Absorbing-Splatter/dp/B087JZ9T5B ; https://www.walmart.com/ip/Kitchenaid-Gourmet-Odor-Absorb-Splatter-Screen-in-Black/336511269
- https://www.thekitchn.com/the-odorabsorbing-splatter-screen-product-review-195873 ; https://oakandrowan.com/best-splatter-screens
- https://www.coopersofstortford.co.uk/odour-absorbing-splatter-screen/
- https://cookvision.com/collections/fritaclean ; https://cookvision.com/products/nesto-fritacelan-deckel-mit-geruchsmindernden-filter-o-24-28-cm ; https://www.amazon.de/cookvision-Pfannendeckel-Fritaclean-Edelstahlfilter-Kondenswasser-Auffangrinne/dp/B0D2L9JT8M ; https://mylifecare.de/kuecheninnovationen/fritaclean-pfannendeckel/ ; https://brk-germany.info/produkte/cookvision/
- https://www.cjbarnard.com/enterprise-smoke-deflector-lid-1
- https://www.microwave-grill.com/product-category/pot-lid-series/ ; https://www.microwave-grill.com/how-an-odor-eliminating-pot-lid-reduces-kitchen-smoke-and-odors/
- https://www.samsclub.com/reviews/product/13972565622 ; https://www.influenster.com/reviews/t-fal-odor-less-deep-fryer ; https://www.amazon.com/T-fal-FR600D51-Stainless-Filtration-3-5-Liter/dp/B07WXN1963
- https://www.services.t-fal.ca/en/accessories-store/CHARCOAL-FILTER-XA142000/a/1510002514 ; https://www.services.t-fal.com/accessories-store/Filter-XA142051/a/1510001721 ; https://www.manualslib.com/manual/2021796/T-Fal-Fr600d51.html?page=25 ; https://www.amazon.com/T-Fal-Charcoal-Replacement-FR600D51-Accessories/dp/B0D1VXNT9N
- https://www.trustedreviews.com/reviews/tefal-fr804-oleoclean-pro-deep-fat-fryer ; https://theappliancesreviews.com/filtration-system-in-a-deep-fryer/

**Asia**
- https://www.nikkei.com/article/DGXZQOUC0918H0Z00C22A3000000/ ; https://kaden.watch.impress.co.jp/docs/news/1351252.html ; https://allabout.co.jp/gm/gc/498344/ ; https://www.rentio.jp/matome/2023/08/xgrill-premium-review/ ; https://www.rakuten.ne.jp/gold/yamazenkaden/lp/xgrillpremium/ ; https://dime.jp/genre/1262151/
- https://news.yahoo.co.jp/articles/b4dc5ecc383a30bc5d7df8fabcb4630f37e9b552 (XGRILL promotion price)
- https://akiba-pc.watch.impress.co.jp/docs/news/news/1401000.html ; https://food.biglobe.ne.jp/rankings/23504/
- https://www.wadiz.kr/web/campaign/detail/123221 ; https://www.wadiz.kr/web/campaign/detail/52284
- https://www.gizmochina.com/2026/08/14/xiaomi-launches-new-european-style-smart-hood-with-self-cleaning-impeller/ ; https://i.ifeng.com/c/8wQSfsD9dAZ

**Concepts**
- https://www.yankodesign.com/2012/06/20/non-aromatic-cooking/ ; https://www.yankodesign.com/2017/12/07/kitchen-fumes-begone/ ; https://www.yankodesign.com/2022/08/29/this-simplified-cooking-curifier-absorbs-oil-fumes-for-easy-desktop-cooking/ ; https://www.goldenpin.org.tw/en/winners/720 ; https://www.yankodesign.com/2026/09/16/genius-saucepan-lid-design-sits-vertically-on-your-kitchen-counter-while-you-cook/

**Patents:** listed under section 8.1.
