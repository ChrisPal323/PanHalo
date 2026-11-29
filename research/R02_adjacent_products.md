# R02 — Adjacent products: portable hoods, smokeless grills, odor filters

Research date: 23 November 2026. Author: adjacent-products researcher, PanHalo V2 redesign team.

## 0. Method, provenance tags, and limits of this report

**How this was done.** About 85 web searches (varied phrasing, standard and extended depth) across manufacturer pages, crowdfunding records, retailer listings, press reviews, standards summaries and peer-reviewed work.

**Two limits you need to know about before relying on any number here:**

1. **No page was read in full.** The page-fetch tool could not resolve any external host from this sandbox (gearpatrol.com, consumerreports.org, homecrux.com and manuals.plus all failed the same way), so every fact below comes from search-result extracts of the cited page, not from me reading the page end to end. Numbers that I could cross-check between two or more independent extracts are marked high confidence; single-extract numbers are marked medium or low.
2. **The shared search budget ran out** before four planned look-ups were done: AMZCHEF hood specs, Weller WSA350 specs, budget (KOTTO-class) solder extractors, and a last attempt to establish whether Oilvent ever shipped. Those are listed in section 17 as open items.

**Provenance tags used on every number:**

| Tag | Meaning |
|---|---|
| [datasheet] | Manufacturer spec sheet, manual or official spec table |
| [vendor claim] | Marketing claim by the maker or seller, no test method given |
| [retail listing] | Price or spec as shown on a retailer or the maker's shop page |
| [crowdfunding record] | Kickstarter / BackerKit / Kicktraq campaign record |
| [measured study] | Peer-reviewed or national-lab measurement |
| [review measurement] | A reviewer measured it with an instrument |
| [review opinion] | A reviewer's qualitative verdict |
| [my estimate] | Computed by me; the arithmetic is shown |
| UNVERIFIED | I could not confirm it; the reason is stated |

---

## 1. Executive summary

1. **PanHalo has a direct predecessor: Oilvent.** A "pot-lid range hood" (stainless mesh splash guard with a fan-and-filter chimney handle, 2x 18650 cells) raised **$205,906 from 2,054 backers** on Kickstarter in June–July 2024 at a $75 early-bird price [crowdfunding record]. I found no retail listing and no evidence of delivery as of November 2026 (UNVERIFIED either way). This is almost certainly the "~$250k, not delivered" campaign in the founder's notes. It validates demand and the $75–100 price point, and it means "world's first" claims are off the table.
2. **Open portable hoods need 42–106 CFM and make 56–74 dBA to achieve partial capture.** AirHood 1: 42/58/75 CFM at 60/68/74 dBA. AirHood 2 PRO: 46/64/83/96 CFM at 56/63/69/74 dBA [datasheet]. Independent reviewers consistently say: good on grease, weak on smoke and odor, loud.
3. **The whole category runs thin carbon at far too high a velocity.** AirHood's charcoal disc is 140 mm diameter by 8 mm; at 75 CFM that is about 2.3 m/s face velocity and about 3.5 ms contact time [my estimate]. PanHalo V1's 2 mm carbon sheet is in the same regime (2.4–4.7 ms). This is the mechanistic reason odor performance disappoints, and it is the clearest engineering opening.
4. **Nobody in the category has a real particulate stage.** Mesh plus "polymer/cotton" pad plus carbon is universal. A Dutch lab study found a carbon-filter recirculating hood cut PM2.5 by only about 30% [measured study]; a Berkeley Lab study of smokeless ashtrays found commercial units "substantially ineffective" because of poor media and bypass, while a HEPA-media prototype exceeded 90% particle removal [measured study].
5. **Noise is the number-one complaint, and the fan laws say enclosure is the cure.** AirHood's own published RPM/dBA pairs follow the 50·log10(speed ratio) rule within a few dB. Needing 6–13 CFM instead of 42–106 CFM is worth tens of dB on paper; a realistic target is 42–45 dBA at 1 m, more than 10 dB below any portable hood's lowest setting.
6. **Heat is the category's unsolved problem.** The wireless AirHood "must not be used in combination with gas stoves or next to open flames" [datasheet]; clone housings melt; one AirHood cowl deformed. A lid that sits on the pan is in a harsher place than any of these. Hot-side materials and battery placement are make-or-break, and a credible gas-stove rating would be a real differentiator.
7. **Smokeless grills prevent smoke rather than capture it** (hold the surface at 230–260 °C, drop fat onto a cool or wet tray). Reviewers call them "low-smoke, not smokeless". They replace the cook's pan and cannot sear like cast iron. PanHalo attacks the case they give up on.
8. **Credible brands word claims as "up to N% less X versus a named baseline", with a footnote.** Philips: "up to 80% less smoke" versus "a US leading indoor electrical grill when grilling 2 batches of 4 beef burgers". T-fal: "up to 74% of odors". Yamazen: 94% smoke cut versus its own hot plate, lab named. Nobody credible claims elimination.
9. **Consumables are cheap in this category, and backers notice when they are not.** AirHood: $17.99 for five discs, about 100 h each. Instant: $7.99 for four. T-fal: 35–50 frying sessions per charcoal filter. An Oilvent backer: "too expensive due to filters and batteries in the long run".
10. **The gap a lid can own:** sealed, see-through, powered capture on the cook's own pan at real searing temperature, with real filter media, quiet, light, gas-rated, dishwasher-safe wet parts, $79–89, and measured claims. Sell on room PM2.5 and decibels, never on CFM.

---

## 2. AirHood 1 and AirHood 2 (the category leader)

### 2.1 Crowdfunding record

| Item | Value | Provenance |
|---|---|---|
| AirHood 1 Kickstarter | **$391,642 pledged, 3,153 backers**, goal $20,000 | [crowdfunding record] [Kickstarter](https://www.kickstarter.com/projects/theairhood/airhoodtm), [Kicktraq](https://www.kicktraq.com/projects/theairhood/airhoodtm/) |
| Funding window | 2 May – 17 June 2022 (45 days) | [crowdfunding record] same |
| Average pledge | $124.21 | [crowdfunding record] [BackerKit](https://www.backerkit.com/projects/theairhood/airhoodtm); checks: 391,642 / 3,153 = 124.21 |
| Entry pledge | from $99 (wired unit, one oil filter, five charcoal filters) | [vendor claim] via [New Atlas](https://newatlas.com/around-the-home/airhood-portable-range-hood/) |
| Kickstarter + Indiegogo combined | "more than half a million US dollars" | [vendor claim] [AirHood About Us](https://theairhood.com/pages/about-us) |
| AirHood 2 crowdfunding | None found. AirHood 2 appears to have launched direct and on Amazon in early 2025 | UNVERIFIED (absence of evidence only) |

### 2.2 Specifications

| Parameter | AirHood 1 (wired AH-01A*, wireless AH-01B*) | AirHood 2 / 2 PRO | Provenance |
|---|---|---|---|
| Airflow by speed | 1.1–1.33 / 1.45–1.8 / 2.0–2.5 m³/min; listed elsewhere as **42.4 / 58.2 / 75.4 CFM** (20 / 27.5 / 35.6 L/s) | **46 / 64 / 83 / 96 CFM** (21.7 / 30.2 / 39.2 / 45.3 L/s); 96 is Turbo | [datasheet] [EU spec sheet](https://theairhood.eu/products/airhood%C2%AE-single-item), [manual](https://manuals.plus/airhood/ah-01bg-wireless-portable-kitchen-hood-manual), [AirHood 2 PRO page](https://theairhood.com/products/airhood%C2%AE-2-pro-new) |
| Fan speed | 3,100 / 4,000 / 5,000 rpm | not published | [datasheet] same |
| Noise | "<60 / 65 / 70 dBA at 1 m in a sound-proof room" on the official sheet; 60 / 68 / 74 dBA on retailer and manual pages | **56 / 63 / 69 / 74 dBA** | [datasheet]; the two AirHood 1 sets differ in method. The 60/68/74 set is the one consistent with AirHood's own "4.6 dB quieter per level" comparison |
| Battery | Li-ion **4,400 mAh at 11.1 V = 48.8 Wh**, built in (wireless model only) | Optional pack, Li-ion 4,500 mAh, voltage not published, **$44.99** | [datasheet]; Wh is [my estimate: 4.4 Ah x 11.1 V] |
| Runtime | > 480 / 240 / 120 min | > 250 / 150 / 80 / 50 min | [datasheet] |
| Recharge | < 180 min | < 150 min | [datasheet] |
| Mains adapter | 13 V DC, 3 A, 39 W (rated 36 W) | not found | [datasheet] |
| Size | 334 x 221 x 140 mm | about 324 x 213 x 141 mm (12.74 x 8.39 x 5.55 in) | [datasheet] for AirHood 1; AirHood 2 from one secondary site, medium-low confidence |
| Mass | 1.78–1.82 kg (4.01 lb wireless, 3.92 lb wired) | about 1.65 kg (3.64 lb) without battery | [datasheet] / secondary, as above |
| Grease filter | Stainless mesh, 145 mm dia x 3 mm, dishwasher safe | Same concept | [datasheet] |
| Odor filter | Charcoal disc **140 mm dia x 8 mm**, carbon content ≥ 70%, replaceable | Same disc, or optional ceramic honeycomb carbon | [datasheet] |
| Gains claimed over AirHood 1 | — | +28% airflow, +82% "suction power", −4.6 dB per level | [vendor claim] [comparison blog](https://theairhood.com/blogs/kitchen/choosing-the-right-airhood) |

Some copies of the AH-01BE/BU manual say "up to 3 hours" of runtime "depending on the power level" rather than 8 h on low; I treat the per-speed table as the better source and note the conflict.

### 2.3 Price

| Item | Price | Provenance |
|---|---|---|
| AirHood 1 wired / wireless at launch | $140 / $180 | [retail listing] via [Gear Patrol](https://www.gearpatrol.com/home/airhood-portable-range-hood-review/) |
| AirHood 1, March 2025 | $159.99 | [retail listing] [AirHood blog](https://theairhood.com/blogs/kitchen/choosing-the-right-airhood) |
| Wireless "Daily Trio" as tested by Consumer Reports | $212 | [retail listing] via Consumer Reports extract |
| AirHood 2 PRO | **$199.99** (seen at $186.99; $220 quoted as list elsewhere) | [retail listing] [AirHood shop](https://theairhood.com/collections/airhood-shop) |
| AirHood 2 battery pack | $44.99 | [retail listing] same |
| AirHood 2 PRO Premium Set | $279.99 | [retail listing] [Premium Set](https://theairhood.com/products/airhood-2-pro-premium-set) |

A cordless AirHood 2 PRO therefore costs about **$245**.

### 2.4 Filters and consumables

| Item | Value | Provenance |
|---|---|---|
| Charcoal discs, pack of 5 | **$17.99** official; $14.99 on Amazon | [retail listing] [AirHood](https://theairhood.com/products/airhood%C2%AE-charcoal-filters), [Amazon](https://www.amazon.com/AirHood-Charcoal-Activated-Absorber-Content/dp/B0DYK6GHJT) |
| Claimed life | Box of 5 lasts "about 500 hours of cooking, or approximately two years of daily usage" | [vendor claim] same |
| Cost per disc, per hour | $3.60 per disc; 100 h per disc; $0.036 per hour | [my estimate: 17.99/5; 500/5; 17.99/500] |
| Annual cost at 5 h/week | about $9.35 | [my estimate: 260 h x $0.036] |
| Premium Honeycomb Filter | **$79.99**. Ceramic honeycomb with coconut-husk activated carbon, made with MANN+HUMMEL | [retail listing] [AirHood](https://theairhood.com/products/airhood%C2%AE-2-premium-honeycomb-filter), [Amazon](https://www.amazon.com/airhood-Industrial-Grade-Filter-High-Efficiency/dp/B0DYDWM5T3) |
| Honeycomb claims | 41% more airflow than the standard disc; "up to 6x the lifespan"; a year at 12 cooking hours a week before regeneration | [vendor claim] same; 12 x 52 = 624 h, which is 6.2x the 100 h disc, so the claim is internally consistent |
| Honeycomb regeneration | Bake in oven or air fryer at 360–390 °F (182–199 °C) for 1–2 h in its oven-safe silicone sleeve | [vendor claim] same |

Two things to take from this. First, units ship with two to five discs depending on the bundle, so the consumable is nearly free for the first year or two; AirHood's recurring revenue is weak and they added an $80 upsell. Second, **swapping the standard disc for an open honeycomb raises airflow 41%**, which tells you the 8 mm carbon disc is a dominant part of the system resistance. Their fan is filter-limited.

### 2.5 Engineering numbers derived from the published specs

All [my estimate].

| Derived quantity | Low | Mid | High | How computed |
|---|---|---|---|---|
| AirHood 1 electrical power (upper bound) | 6.1 W | 12.2 W | 24.4 W | 48.84 Wh divided by 8 / 4 / 2 h. Runtimes are quoted as "greater than", so these are ceilings |
| AirHood 1 flow per watt | 6.9 CFM/W | 4.8 CFM/W | 3.1 CFM/W | flow / power above |
| Face velocity at the charcoal disc | 1.30 m/s | 1.78 m/s | **2.31 m/s** | flow / (π x 0.07² = 154 cm²) |
| Carbon contact time (8 mm) | 6.2 ms | 4.5 ms | **3.5 ms** | 0.008 m / face velocity |
| AirHood 2 power if the pack is 11.1 V (UNVERIFIED voltage) | 12 W | 20–37 W | 60 W | 49.95 Wh over 250 / 150 / 80 / 50 min. If the pack is 14.8 V the figures are a third higher |

**Noise scaling check.** For one fan on one system, sound power changes by about 50·log10 of the speed ratio.

| Step | Predicted | Published |
|---|---|---|
| AirHood 1, 5,000 → 3,100 rpm | −10.4 dB | −10 dB (official sheet) or −14 dB (retailer set) |
| AirHood 1, 5,000 → 4,000 rpm | −4.8 dB | −5 or −6 dB |
| AirHood 2, 96 → 46 CFM | −16.0 dB | −18 dB |

The rule holds on real products in this category to within about 2–4 dB. That matters for PanHalo: flow, and therefore tip speed, is the lever that sets noise.

### 2.6 What independent reviewers found

| Source | Method | Verdict | Provenance |
|---|---|---|---|
| [Consumer Reports](https://www.consumerreports.org/appliances/range-hoods/airhood-portable-range-hood-review-a1158238055/) | Adapted their range-hood rig (smoke machine and PVC pipe network), simulated a single pan, judged clearing visually; also a month of nightly cooking. Tested the wireless Daily Trio | "Really shines when it comes to moving the air." Roughly the equivalent of **4 out of 5 on its highest setting** compared with installed hoods. Did not compare against a vented hood in use; notes AirHood makes no claims about gas-stove byproducts such as nitrogen oxides | [review measurement], but the score reaches me only through secondary extracts ([The Inventory](https://theinventory.com/airhood-wireled-portable-kitchen-range-hood-premium-bundle-cadmium-orange-0db6673d), [AirHood press page](https://theairhood.com/pages/press-reviews)); the article is paywalled. Medium confidence |
| [Gear Patrol](https://www.gearpatrol.com/home/airhood-portable-range-hood-review/) | Home use | Impressive on oil and steam. "If there's one area of ventilation where the AirHood disappoints, it's with smoke and odor." Smoky meals still filled the kitchen on the highest setting; only the top speed gave the desired result. Worth it for an apartment with an electric stove and no hood | [review opinion] |
| [Family Handyman](https://www.familyhandyman.com/article/airhood-review/) | Daily use for a month | Positive overall; "a solid 95% reduction in smoke" (the reviewer's impression, not a measurement). "The biggest downside to the AirHood is the noise... exceptionally noisy", to the point you can barely hear anything else | [review opinion] |
| Noise remarks across the review set (my extracts do not pin each to one outlet) | — | "Very loud — particularly the wired version, which almost sounds like a box fan"; "reaches about 70 dB, which is comparable to the sound of a vacuum cleaner" | [review opinion] |
| [Restech Today](https://restechtoday.com/testing-out-airhood-the-portable-cooking-range-ventilation-hood/) | Induction cooktop, indoor air-quality monitor a few feet away tracking PM2.5 and VOCs | Room pollutant levels down **about 20%**. Single informal run, no controls | [review measurement], low confidence |
| [Gear Style Mag](https://gearstylemag.com/when-you-dont-have-a-range-hood-theres-airhood-a-review/) | Deliberately burned burger | "Will not purify smoke-filled air with any efficiency"; use it preventively | [review opinion] |
| [RV Inspiration](https://rvinspiration.com/kitchen-ideas/airhood-review/) | RV use | Smoke and odor "a little disappointing", better than nothing; top speed "probably even louder than my overhead range hood"; about 70 dB | [review opinion] |
| [Trustpilot](https://www.trustpilot.com/review/theairhood.com) | — | TrustScore 3 of 5 from only 4 reviews. One: "plastic cowl started deforming during use", emails unanswered. One: stopped working after a few uses | [review opinion], tiny sample |
| Serious Eats | — | Reported second-hand as calling it an effective substitute mainly for electric and induction cooking, with a caution about flame distance for gas | UNVERIFIED (not found directly) |

### 2.7 Heat and battery restrictions

- The wireless manual: "The AirHood must not be used in combination with gas stoves or next to open flames and must not be placed on hot surfaces. High temperatures can damage the AirHood's performance and reduce the battery's lifespan." [datasheet] [AH-01BU manual](https://manuals.plus/airhood/ah-01bu-wireless-portable-kitchen-hood-manual)
- The EU FAQ allows the wired unit near gas only with "a sufficiently large distance to the stove to avoid heat damage" and recommends electric stoves for the wireless one. [vendor claim] [EU FAQ](https://theairhood.eu/pages/faq)
- No minimum distance is published.

---

## 3. Lid-type predecessors and passive lid products

### 3.1 Oilvent — the direct predecessor

| Item | Value | Provenance |
|---|---|---|
| Campaign | "Oilvent: World's Unique Portable Range Hood", also marketed as "world's first pot lid range hood" | [crowdfunding record] [Kickstarter](https://www.kickstarter.com/projects/1429551207/a-groundbreaking-kitchen-product-crafted-for-your-well-bein) |
| Raised | **$205,906 from 2,054 backers**, goal $1,000 | [crowdfunding record] same |
| Window | 11 June – 16 July 2024 (35 days) | [crowdfunding record] same |
| Average pledge | $100.25 | [crowdfunding record] [BackerKit](https://www.backerkit.com/projects/1429551207/a-groundbreaking-kitchen-product-crafted-for-your-well-bein); checks: 205,906 / 2,054 = 100.25 |
| Early-bird price | $75 | [vendor claim] via [Homecrux](https://www.homecrux.com/oilvent-worlds-first-pot-lid-range-hood/260231/) |
| Architecture | Stainless **mesh** splash guard as the "lid"; the handle is a chimney holding fan and filters; recirculates. Can also stand upright beside the stove as a small hood | [vendor claim] [Yanko Design](https://www.yankodesign.com/2024/06/21/this-saucepan-lid-with-a-built-in-chimney-to-filter-fumes-might-be-the-most-brilliant-idea-of-the-decade/), [Coolthings](https://www.coolthings.com/oilvent-portable-range-hood-and-oil-splatter-guard/) |
| Operating principle, in their words | The lid fits closely along the pan edge "creating a semi-enclosed space", so a small fan can pull the smoke in | [vendor claim] [Kickstarter FAQ](https://www.kickstarter.com/projects/1429551207/a-groundbreaking-kitchen-product-crafted-for-your-well-bein/faqs) |
| Fan | 3 speeds, up to 5,200 rpm; "centrifugal technology"; impeller is removable and dishwasher-safe | [vendor claim] [Gadgetify](https://www.gadgetify.com/oilvent/), Homecrux |
| Noise | 42 dB | [vendor claim]; no distance or speed stated. Treat as a low-speed figure |
| Mass | 920 g (about 2 lb) | [vendor claim] Homecrux, Coolthings |
| Pan fit | Flat-bottomed pans and woks 20–38 cm | [vendor claim] Homecrux |
| Power | Two removable 18650 cells, "over two hours" per pair, external charging dock | [vendor claim] Coolthings |
| Charge time | "10–20 minutes" | [vendor claim]. Implausible for 18650 cells at safe charge rates; I do not believe it |
| Filter stack | High-density steel mesh, PP cotton pad, activated-carbon sponge | [vendor claim] [Trend Hunter](https://www.trendhunter.com/trends/oilvent) |
| Filter life | One filter per kit; "2–3 months at about 10 uses a month", so 20–30 uses | [vendor claim] Kickstarter FAQ |
| Efficacy | "Over 90%" oil-fume extraction, set against "about 75%" for traditional hoods | [vendor claim] [HugeBackers](https://hugebackers.com/oilvent%EF%BC%9Aworlds-unique-portable-range-hood/); no test method |
| Materials | "V0-grade fire-resistant materials", described as safe on gas burners | [vendor claim] Kickstarter FAQ |
| Delivery | August 2024: "preparation phase for production". A backer: "Yeah delays for sure". Campaign page last updated 28 April 2025. No Amazon or own-store listing found in November 2026 | UNVERIFIED. I could not read the Kickstarter comments or updates |
| Backer sentiment | "Genius idea"; "too expensive due to filters and batteries in the long run" | [review opinion] [BackerClub](https://backerclub.co/projects/2175/oilventworlds-unique-portable-range-hood) |

**What Oilvent means for PanHalo:**

- **Demand and price are validated.** Two thousand people paid an average of $100 for a powered pan lid with no independent proof it worked.
- **Their architecture is the one the founder already rejected.** A mesh lid leaks smoke everywhere the fan's capture velocity does not reach. A sealed clear dome is a real, explainable difference.
- **Their "stand-up hood" mode is the founder's "later experiment".** It exists already, and at lid-scale airflow it cannot work as an open hood: AirHood needs 42–96 CFM in the open and still earns weak smoke reviews. I recommend dropping stand mode from the roadmap.
- **Their filter stack is the same weak one** (mesh, pad, carbon sponge). Real media is open ground.
- **If they did not deliver, backers in this niche are once bitten.** A working demo with measurements, and a conservative delivery date, are worth more than polish.

### 3.2 Expired prior-art patent

**US 6,997,975 B2, "Universal pan lid absorbing and filtering steam and smell"** (inventor and assignee Roberto Stefanoni). Italian priority 30 August 2002, US filing 20 August 2003, granted 14 February 2006, status "Expired – Fee Related", adjusted expiration 28 January 2024. It describes a lid whose central body is a suction filter of coconut activated charcoal, a filter that changes color at saturation, and optionally "a battery operated sucking fan housed in the knob". [datasheet] [Google Patents](https://patents.google.com/patent/US6997975)

Implications: the basic idea of a fan-and-carbon knob on a universal lid is public domain, which helps freedom to operate and blocks anyone, including PanHalo, from claiming it broadly. Patentable ground, if any, is in specifics: air-wash geometry, the cartridge, thermal isolation of the battery. A proper patent search is still needed; Oilvent may hold Chinese or US filings I did not look for. A passive product, "ROSO Lids ARIA universal pan and pot lid odor filter", was listed at $21.85 ([listing](https://picclick.com/ROSO-Lids-Aria-Lid-Universal-Pan-amp-292047758155.html)); its link to this patent is UNVERIFIED.

### 3.3 Passive splatter and odor products

| Product | Price | Finding | Provenance |
|---|---|---|---|
| KitchenAid odor-absorbing splatter screen (carbon layer) | about $15–19 | America's Test Kitchen: it worked; with bacon, "the bacon smell barely escaped the skillet". But the carbon layer makes it **opaque**, so cooks could not see doneness, and the filter "cannot be replaced" and fades | [review opinion] [America's Test Kitchen](https://www.americastestkitchen.com/equipment_reviews/1618-splatter-screens) |
| "Odor-Absorbing Splatter Screen" | $14.99 | "Surprisingly effective"; lifting it to stir lets aromas out | [review opinion] [The Kitchn](https://www.thekitchn.com/the-odorabsorbing-splatter-screen-product-review-195873) |
| Farberware Pro 11 in odor-absorbing screen | $18.74 | — | [retail listing] [Walmart](https://www.walmart.com/reviews/product/1898549304) |
| Frywall (silicone splatter cone) | five sizes, price rising with size | Shark Tank 2018, $100,000 for 10%. Lifetime revenue reported at about $9.5 million by August 2024; sources conflict | secondary press, low-medium confidence, [Food Republic](https://www.foodrepublic.com/1390505/frywall-shark-tank-now/) |

Takeaways: even a passive carbon layer over a pan noticeably cuts odor, which is encouraging for an active system with far more carbon. Visibility is a real requirement; the clear dome is a selling point, not just styling. And a pan-top splatter accessory can be a multi-million-dollar product at $20–30.

---

## 4. Amazon and Alibaba portable "desktop range hood" clones

### 4.1 Specifications as published

| Product | Price | Airflow | Noise | Power | Mass and size | Filters | Provenance |
|---|---|---|---|---|---|---|---|
| Airthereal RH180 (corded) | $99.99 list; deals $69–73 | "CADR 106 CFM (180 m³/h)" | < 60 dB(A) | 24 W | 1.3 kg; 211 x 168 x 373 mm | Aluminum mesh + carbon; oil cup. Replacement set **$16.99** | [datasheet] / [retail listing] [Airthereal](https://airthereal.com/products/rh180-portable-desktop-range-hood-european-version), [Amazon.ca](https://www.amazon.ca/AIRTHEREAL-RH180-Range-Hood-Portable/dp/B0CX8TXP1D), [deal](https://theinventory.com/airthereal-rh180-portable-range-hood-3-fan-speed-large-oil-collection-cup-d45033b7) |
| Airthereal RH180B (battery) | $129.99 list; deals $110–120 | same class | about 50 dB on one listing | four 4,000 mAh cells; up to 5 h low, 3 h medium | 2.0 kg (4.5 lb) | same | [retail listing] [Newegg](https://www.newegg.com/p/0EZ-00NP-008K9), [Airthereal](https://airthereal.com/products/rh180b-portable-desktop-range-hood-rechargeable) |
| CIARRA Hood To Go | $129.99 list; $89.99 seen | "> 70 CFM"; "2 m³/min" (120 m³/h); 2 speeds | 6.5 sones; 65 dB on listings | 24 W, DC motor | 1.35 kg (2.98 lb) | Aluminum + carbon + polymer pads | [datasheet] / [retail listing] [CIARRA](https://us.ciarraappliances.com/pages/ciarra-hood-to-go), [Walmart](https://www.walmart.com/ip/Ciarra-HOOD-TO-GO-Portable-Mini-Desktop-Range-Hood-Shadow-Noir/7717452844) |
| BREETEE | $99.99 list; deals $85–95 | 95 CFM | 50–65 dB over 3 speeds | 24 V DC, 36 W | 1.27 kg (2.8 lb); 368 x 203 x 165 mm | "5-layer"; ships with 6–12 carbon pads | [datasheet] / [retail listing] [BREETEE](https://breetee.com/products/breetee-portable-range-hood-1), [Amazon](https://www.amazon.com/BREETEE-Portable-Range-Hood-Kitchen/dp/B0DCGFL9L8) |
| TUCO | $129.99 list; $109.99 sale | not published | "< 60 dB" or "50–65 dB" | 3 speeds to 3,600 rpm | — | Polymer pad + aluminum "condensation net" + carbon | [retail listing] [TUCO](https://www.tucohome.com/products/portable-range-hood) |
| Unbranded 120 CFM unit | $95 | 120 CFM (unverified) | 52 dB | mains | — | 10 carbon filters in the box | [retail listing] [deal page](https://theinventory.com/portable-range-hood-sale-rv-dorm-kitchen-ventilation) |
| Generic countertop units | $48–90 | about 70 CFM | "low noise" | — | — | mesh + pads | [retail listing] [Wayfair](https://www.wayfair.com/keyword.php?keyword=portable+kitchen+exhaust+fan+countertop), [deal page](https://theinventory.com/counter-top-kitchen-exhaust-fan-small-range-hood-for-rv-indoor-bbq-hot-pot-e01c0b6a) |
| Alibaba USB mini hoods (factory price) | **$6.75–8.60** at 10–120 units; larger units $39.50 at 100 | not stated | "low noise" | 5 V, 8 W; 2,000–3,000 mAh | — | washable pad | [retail listing] [Alibaba](https://www.alibaba.com/showroom/portable-usb-charging-desktop-range-hoods_2.html) |

Cautions on reading this table:

- None of these airflow figures is independently measured. Airthereal's "CADR" borrows air-purifier vocabulary for what is really free-air fan flow; one reseller even prints "180 CFM" by confusing it with 180 m³/h.
- Price per claimed CFM runs **$0.94–2.32** [my estimate: list price / claimed CFM]. A $79 PanHalo moving about 10 CFM would be near $8 per CFM. PanHalo must never be compared on CFM.
- The factory price of a complete USB mini hood ($7–9) is a useful sanity check on what a small fan, battery, switch and molded shell cost in volume.

### 4.2 What buyers say

| Theme | Evidence | Provenance |
|---|---|---|
| Honest listings admit the limits | BREETEE: "Best results at ~4 in. Not designed to replace a full-size hood." A $60 unit: "not designed for heavy frying, large burners, or the kind of smoke output you'd get from searing a steak indoors" | [vendor claim] Amazon listing; [deal page](https://theinventory.com/counter-top-kitchen-exhaust-fan-small-range-hood-for-rv-indoor-bbq-hot-pot-e01c0b6a) |
| Weak suction | One-star reviews describe units "failing to move any cooking steam". CIARRA buyer: "it doesn't do anything. There is no real carbon filter." CIARRA's own blog: it "only became truly effective at fan level 2" beside a simmering pot | [review opinion] [Small Appliances Hub](https://www.smallapplianceshub.com/post/detail/321/), [CIARRA blog](https://www.ciarraappliances.com/blogs/news/portable-cooker-hood-review) |
| Noise | Quiet on low, "significant noise at high speeds" | [review opinion] [Walmart reviews](https://www.walmart.com/reviews/product/7844651525?page=3) |
| Reliability | Units dead within days; CIARRA units failing at about three months | [review opinion] same; [deal page](https://theinventory.com/ciarra-portable-range-hood-2-speed-desktop-kitchen-exhaust-fan-2846fb25) |
| Heat | Airthereal's "thin plastic can melt if placed near heat" | [review opinion] via Airthereal review extracts |
| Battery | RH180B buyers report weak suction and short battery life | [review opinion] retailer reviews |
| Ratings | Airthereal RH180: 4.1 of 5 (182 ratings). CIARRA: about 4.1 of 5 from nearly 1,000 (third-party analysis). One no-name unit: 2.3 of 5 from 65 | [retail listing] |
| What they like | Portability, small size, hot pot and indoor grilling at the table | [review opinion] |

Many "best portable range hood" articles are affiliate listicles with invented test numbers. I have not used any of their performance figures.

---

## 5. Smokeless indoor grills and Ninja's smoke-control systems

### 5.1 How each system actually works

| Product | Price | Smoke strategy | Claim wording | What testers found | Provenance |
|---|---|---|---|---|---|
| **Ninja Foodi Smart XL** (FG551), closed-lid convection grill | $280–310 | **Prevention plus containment:** temperature-controlled grate, a metal-mesh **splatter shield** under the lid over the fan, a "cool-air zone", and usage rules | "The combination of chef-recommended grilling practices, a temperature-controlled grill grate, splatter shield, and cool-air zone reduces smoke" | "Low-smoke, not smokeless"; the shield "cuts smoke; it doesn't stop it". Ninja says to remove and clean the shield after every use and between batches after two in a row, "because a greasy shield adds smoke". Owners: "love it but hate to clean it" | [vendor claim] + [review opinion] [SmokyHQ](https://www.smokyhq.com/reviews/ninja-foodi-smart-xl-6-in-1/), [Reviewed](https://www.reviewed.com/cooking/features/ninja-foodi-grill-review-heres-how-it-actually-works) |
| **Ninja Sizzle** (GR101), open grill and griddle | $149.99 list; sold at $70–120 | **Prevention plus splatter guard:** a removable **perforated mesh lid** and per-food temperature guidance; 500 °F (260 °C) maximum on most listings (one lists 450 °F and 1,200 W) | Sold as a "Smokeless Indoor Grill & Griddle" | The lid is perforated rather than sealed to avoid trapping moisture. Mixed: one tester "never observed smoke"; another saw smoke at about 8 minutes and lowering the lid "helped only a little"; "not smokeless with fatty foods" | [retail listing] [SharkNinja](https://www.sharkninja.com/ninja-sizzle-smokeless-indoor-grill-griddle/GR101.html); [review opinion] [Real Homes](https://www.realhomes.com/reviews/ninja-sizzle-smokeless-indoor-grill-and-griddle-review), [IM](https://im.com.au/home-appliances/ninja-sizzle-gr101-indoor-grill-and-flat-plate-an-indoor-bbq-review/) |
| **Philips Smoke-less Indoor Grill** (HD6371) | price not found (Philips' US shop page was unavailable) | **Prevention:** infrared emitters on the two long sides heat the grate; the drip tray below stays cool; fixed 446 °F (230 °C) | "Up to 80% less smoke*", footnoted: versus "a US leading indoor electrical grill when grilling 2 batches of 4 beef burgers (1/4 lb, 18% fat)" | "Certainly wasn't smokeless"; "no grilled flavor whatsoever"; one measured about 410 °F after 8 minutes. Cleanup is the consistent praise | [vendor claim] [Philips](https://www.usa.philips.com/c-p/HD6371_94/avance-collection); [review opinion] [The Kitchn](https://www.thekitchn.com/philips-indoor-grill-review-23177074) |
| **Tenergy Redigrill** | $110–135 | Same infrared, cool-tray idea; two infrared bulbs; 446 °F | "80% less smoke than other indoor electric grills" | Radiates a lot of heat upward; small capacity | [vendor claim] / [review opinion] [The Gadgeteer](https://the-gadgeteer.com/2019/02/26/tenergy-indoor-grill-review/) |
| **PowerXL Smokeless Grill** | $99–157 | **Downdraft capture:** a fan pulls smoke down past the plate to a water tray; glass lid | "Turbo Speed Smoke Extractor Technology... Virtually No Smoke" | Mostly praised for low smoke. The fan runs whenever it is plugged in. One owner's fan failed after three uses, "leaving the house smoky". Slow cooking, weak char | [retail listing] + [review opinion] [Best Buy](https://www.bestbuy.com/site/reviews/powerxl-smokeless-grill-black/6301169), [Amazon](https://www.amazon.com/PowerXL-Smokeless-Grill-Interchanable-Char-grilled/product-reviews/B07C9CFNKG) |
| **Cusimax / Techwood** fan grills | about $80 | Same downdraft fan and tray | "95% of smoke" | Smoke detector stayed quiet; "cleaning is time consuming"; continuous fan noise. One blog cites about 55 dB for the fan | [vendor claim]; noise figure UNVERIFIED |
| **Yamazen XGRILL** (Japan), basic | ¥5,258 (about $35 at an assumed ¥150/$) | **Prevention by plate geometry:** fat drains off the plate underside | Smoke cut about 70%, oil splatter cut about 85%, versus Yamazen's own hot plate, tested by Nihon Labotech | — | [vendor claim with named lab] [Kakaku](https://news.kakaku.com/prdnews/cd=kaden/ctcd=2124/id=96438/) |
| **Yamazen XGRILL PREMIUM** (YGMC-FXT130) | ¥19,800–21,880 (about $130–145) | **Geometry plus suction fan:** smoke is drawn from under the plate and exhausted through a filter | "94% smoke cut" versus own hot plate | Filter life and noise not published | [vendor claim] [Yamazen](https://book.yamazen.co.jp/lp/xgrill/), [Yodobashi](https://www.yodobashi.com/product/100000001006527876/) |
| **Iwatani Yakimaru** (gas, passive) | $93–151 | **Prevention:** plate held at about 210–250 °C so fat does not smoke; fat drips into a water dish away from the flame | "Smokeless" | Sellers still advise ventilation | [vendor claim] [Lifehacker Japan](https://www.lifehacker.jp/2021/05/234290lht-iwatani.html) |

### 5.2 What this means for a pan lid

- **Every "smokeless" grill works mainly by not making smoke:** surface capped at 230–260 °C and fat removed from the heat. PanHalo's user is doing the opposite, searing in cast iron well above oil smoke points with fat pooled in the pan. The aerosol load per minute will be far higher than anything these products face. The grease stage has to be sized for it.
- **A fouled mesh makes smoke.** Ninja's every-use cleaning rule exists because grease on a hot shield re-smokes. PanHalo's first-stage mesh sits in the hottest, greasiest spot; it must come off without tools and go in the dishwasher.
- **Ninja chose a perforated lid specifically to avoid trapping moisture.** A sealed dome must prove it does not steam the food. This supports the hypothesis that moisture removal, not smoke capture, sets the minimum airflow.
- **A fan that fails silently turns a smoke product into a smoke source** (PowerXL). Fan-stall detection and a visible "fan running" indicator are cheap insurance.
- **"Smokeless" is a product name, not a claim.** Reviewers and Consumer Reports routinely restate it as "smoke-less".

---

## 6. Korean BBQ and tabletop extraction

| Item | Value | Provenance |
|---|---|---|
| Commercial per-table exhaust | No defensible universal figure; station values run from roughly **90 CFM to well above 200 CFM** | [vendor claim] / trade guide [Eden Restaurant Supply](https://edenrestaurantsupply.com/pages/kbbq-grill-dining-system) |
| Retractable overhead pipe hood | minimum 200 CFM | [datasheet] [Eden](https://edenrestaurantsupply.com/products/retractable-korean-bbq-exhaust-hood) |
| Wall-mount KBBQ hood | 90 CFM | [datasheet] [Hilee](https://hileemarketing.com/saycook-savorx-wall-mount-korean-bbq-exhaust-hood) |
| Downdraft table extractor | 6–7 m³/min (215–250 CFM) | [datasheet] [MEDA](https://medabbqconcept.com/wholesale-korean-downdraft-bbq-extractor-for-desktop-grilling/) |
| Downdraft hibachi table | 845 CFM at 1.25 in. w.g. | [datasheet] [RoasterTech](https://www.roastertech.com/hibachitable) |
| Restaurant hardware cost | Downdraft purifier $185–200 each at 5–10 units; a 4-seat smokeless table $4,150 without ducts or fans | [retail listing] [Cenhot](https://www.cenhot.com/cenhot-smokeless-korean-bbq-grill-downdraft-exhaust-for-restaurant_p251.html), [RoasterTech](https://www.roastertech.com/bbqtable) |
| Home use | No dedicated category. Buyers use the countertop clones of section 4 ("for indoor BBQ, hot pot") or fan grills of section 5 | — |

Even with the intake a hand's width from the grill and ducted outdoors, professionals budget 90–250 CFM per open cooking station. That is the cost of open capture, and it is the number an enclosure avoids.

---

## 7. Appliances with built-in odor filters

| Product | Filter system | Performance claim | Cadence and cost | What users report | Provenance |
|---|---|---|---|---|---|
| **T-fal Odorless fryer** (FR600D51; 3.5 L, 1,800 W) | "Active filtration": a fan pulls fryer vapor through an aluminum mesh and a charcoal cartridge in the lid | "Designed to reduce up to 74% of odors during cooking" | Metallic charcoal filters every **35–50 frying sessions**, with a saturation indicator; foam filters every 20; washable carbon-fibre filters after 80 uses | Mixed. "Fan system works well to reduce smell" versus "smells just as bad as every deep fryer I have ever owned". Odor control "less effective after multiple uses". Buyers "can't find replacement filters" | [vendor claim] [T-fal](https://www.t-fal.com/advanced-deep-fryer-3-5-liters.html); [datasheet] [T-fal support](https://www.services.t-fal.ca/en/instructions-for-use/Products/Electrical-Cooking/Standard-fryer/Odor-Less-Deep-Fryer/csp/8010000642); [review opinion] [Sam's Club](https://www.samsclub.com/reviews/product/13972565622), [Rona](https://www.rona.ca/en/product/t-fal-odorless-deep-fryer-stainless-steel-35-l-8010000642-332034759) |
| **Instant Vortex Plus with OdorErase** (6 qt air fryer) | Two small carbon filters in the exhaust path | "Odor-erasing" | OEM set of 4 for **$7.99** (about $2 each). The appliance prompts replacement; the user resets a counter | Homes & Gardens: "almost entirely eliminate cooking odors". Reviewed lists "OdorErase technology not effective" as a con, possibly on an earlier model | [retail listing] [Instant](https://www.instanthome.com/product/instant-appliances/accessories/vortex/6-quart-odorerase-air-filters-set-4); [review opinion] [Homes & Gardens](https://www.homesandgardens.com/reviews/instant-vortex-plus-6-in-1-air-fryer-with-clearcook-and-odorerase-review) |
| **Vitamix FoodCycler** | Granular carbon canisters | odor control | 2-pack **$24.95** list ($12.95 on sale); about 3 months each; filter light | — | [retail listing] [Vitamix](https://www.vitamix.com/us/en_us/shop/foodcycler-replacement-filters) |
| **Ductless range hoods** (reference) | Charcoal pads | — | Guidance varies: every 3–4 months (Bosch), 3–6 months, 6 months, or 1–3 months or 120 cooking hours (Proline). Sets of 2 at $24.95–39.09 | — | [vendor claim] [Bosch](https://www.bosch-home.com/us/owner-support/get-support/support-selfhelp-how-often-do-you-change-carbon-filter), [Proline](https://prolinerangehoods.com/blog/how-often-replace-kitchen-hood-filters/) |

Three design cues: filter life is stated in **uses** (sessions), not hours, which suits a lid; a **saturation or count-based indicator** is standard on the better products; and **replacement availability is itself a reported failure** (T-fal), so filters must be in stock on Amazon from day one.

---

## 8. Solder-fume extractors and smokeless ashtrays: the thin-carbon precedent

### 8.1 Hakko FA-400, the benchmark "carbon foam and a fan"

| Parameter | Value | Provenance |
|---|---|---|
| Airflow with filter fitted | 1.0 m³/min at 50 Hz, 1.1 at 60 Hz (35–39 CFM) standing; 0.4–0.5 m³/min lying flat | [datasheet] [Hakko](https://www.hakko.com/english/products/hakko_fa400_spec.html) |
| Noise at 1 m | 48 dB (50 Hz), 51 dB (60 Hz) | [datasheet] same |
| Power | 15–24 W depending on mains | [datasheet] same |
| Filter | Urethane foam loaded with activated carbon, 130 x 130 x 10 mm (part A1001) | [datasheet] [Pololu](https://www.pololu.com/product/2794) |
| Unit price | $82–90 | [retail listing] [Hisco](https://www.hisco.com/Product/FA400-04-3021), [iFixit](https://www.ifixit.com/products/smoke-absorber-hakko-fa-400) |
| Filter price | 5-pack $24.96–35.15, so $5–7 each | [retail listing] [GoToPAC](https://gotopac.com/hakko-a1001.html), [Zoro](https://www.zoro.com/hakko-replacement-filter-for-fa-400-pk5-a1001/i/G8816771) |
| Replacement cue | Replace when the filter "turns completely white" | [vendor claim] reseller listing |
| Efficacy | Carbon filter "absorbs up to 80% of the odors"; optional high-efficiency filter "up to 90% of airborne particles" | [vendor claim] reseller, no method |
| Face velocity and contact time | about 1.0 m/s and about 10 ms | [my estimate: 0.0167 m³/s over 169 cm²; 10 mm / 0.99 m/s] |

It is a useful noise anchor: an inexpensive mains axial fan moves 35 CFM through 10 mm of carbon foam at 48–51 dB at 1 m. It is also a warning: hobbyists and safety guidance alike describe carbon-foam bench units as doing little for fine particles. One retailer attributes to the UK safety regulator the description "fume dispersers" for small fan-and-filter bench units (UNVERIFIED against the regulator's own page). Serious extractors add a particulate stage: Hakko's FA-430 uses HEPA media rated 99.97% at 0.3 µm, Weller uses an E10-class filter [vendor claim] ([Hakko FA-430](https://www.hakko.com/english/products/hakko_fa430_feature.html), [Weller](https://www.weller-tools.com/eu/gb/filtration/products/solder-fumes)).

### 8.2 Smokeless ashtrays: a measured study of the same architecture

Berkeley Lab tested four smokeless ashtrays, two commercial and two built by the authors (Journal of the Air & Waste Management Association 45(6):494–500, 1995) [measured study] ([Berkeley Lab](https://eta-publications.lbl.gov/publications/effectiveness-smokeless-ashtrays)):

- The commercial units were "substantially ineffective in removing ETS particles because of the use of low-quality filter media and/or the failure to draw the smoke through the filter".
- A prototype using HEPA filter material achieved **better than 90% particle removal**.
- A prototype with activated carbon and activated alumina removed **70–95%** of 18 measured gas-phase compounds.

This is the closest published analogue to PanHalo: a small fan capturing a smoke plume at its source and recirculating it through a filter. Its two failure causes, bad media and bypass, are exactly what a pan lid must design out. Its success case is the V2 filter hypothesis in miniature.

---

## 9. Independent science that frames what can be claimed

| Finding | Value | Provenance |
|---|---|---|
| Carbon-filter recirculating hood, lab kitchen (26 m³) | PM2.5 reduced only **about 30%**. Fresh carbon removed about 60% of NO2, falling to about 20% within weeks of cooking (56% → 19% after 19 days in the aging test) | [measured study] Jacobs and Cornelissen, 2017, [AIVC](https://www.aivc.org/resource/efficiency-recirculation-hoods) |
| Two recirculating hoods with filters, gas and induction cooking | Both "substantially reduced all particle sizes"; one also "substantially lowered some of the VOCs". About half the PM2.5 from gas cooking was below 0.3 µm, which optical sensors under-report | [measured study] Li et al., Indoor Environments, 2024, [Berkeley Lab](https://eta-publications.lbl.gov/publications/air-pollutant-exposure). The exact percentages were not retrievable: UNVERIFIED |
| Capture efficiency of installed hoods | Lab, 7 hoods: under 15% to over 98%. Field, 15 devices: under 5% to about 100%. About 200 CFM was "necessary, but not sufficient" for more than 75% capture on front burners, and many devices reach that only at "prohibitive noise levels" | [measured study] [Berkeley Lab / OSTI](https://www.osti.gov/biblio/1048291) |
| Over-the-range microwave hoods | Capture 40–85% on front burners, 60–100% on back burners | [measured study] [Berkeley Lab](https://eta-publications.lbl.gov/publications/measured-performance-over-range) |
| US residential kitchen-exhaust benchmark | At least 100 CFM at no more than 3 sones for on-demand kitchen exhaust (as summarized in California energy-code guidance) | standard, via [Energy Code Ace](https://energycodeace.com/site/custom/public/reference-ace-2019/Documents/46indoorairqualityandmechanicalventilation.htm); the standard's own text was not read |

Read together: open capture is flow-hungry and noisy even for real hoods; recirculating filtration can work well when the media is real and can be nearly useless when it is a carbon pad; and carbon's gas-phase performance decays within weeks under cooking load, so filter life must be tested, not assumed. Also note the measurement trap: a cheap optical PM2.5 sensor will under-count the smallest cooking particles.

---

## 10. What customers complain about, ranked by how often it appeared

| # | Complaint | Evidence | Design response for PanHalo |
|---|---|---|---|
| 1 | **Noise** | AirHood "exceptionally noisy"; about 70 dB, "comparable to a vacuum cleaner"; clones loud on high; fan grills drone continuously | Make quiet the headline: 42–45 dBA at 1 m normal, about 50 dBA boost. Low tip speed, generous flow area |
| 2 | **Does not really remove smoke or odor** | Gear Patrol, Gear Style, RV Inspiration; clones "do nothing"; T-fal odor control fades | Enclosure for capture; real particulate media; real carbon mass. Measure and publish |
| 3 | **Heat damage and placement limits** | Wireless AirHood banned from gas; cowl deformation; clone plastic melts; must sit within about 4 inches | Hot-side materials rated for the job; battery far from heat with thermal cutoff; rate it for gas |
| 4 | **Cleaning burden** | Ninja shield after every use; "love it but hate to clean it"; fan-grill cleaning "time consuming" | Dome and grease mesh dishwasher-safe; module twists off with no tools; smooth wipeable underside |
| 5 | **Reliability** | Clones dead in days to three months; PowerXL fan failure filled a house with smoke | Brushless fan kept in clean, cool air; stall detection; visible run indicator |
| 6 | **Filter cost and availability** | Oilvent backer on long-run cost; T-fal buyers cannot find filters; odor screens not replaceable | Washable first stage; cartridge under $8; life stated in cooks; in stock from day one; life indicator |
| 7 | **Battery** | RH180B short battery life; AirHood 2 gives 50 minutes on Turbo and the battery is a $45 extra; 2.5–3 h recharge | Low power draw makes one cell enough for many cooks; USB-C; battery included in the price |
| 8 | **Bulk and weight** | AirHood is a 334 mm, 1.8 kg countertop object; a clone called "too heavy for a portable unit" | The lid stores like a lid; module about 400 g or less; low profile |
| 9 | **Cannot see the food** | America's Test Kitchen on opaque carbon screens | Clear dome, kept clear by air-wash if that works |
| 10 | **Over-promising** | "Smokeless" grills that smoke; "95%" claims with no method | Claims of the form "up to N% less, versus a named baseline, measured" |

---

## 11. How brands word performance claims

| Brand | Wording | Substantiation offered |
|---|---|---|
| AirHood | "Reduces grease, smoke, and cooking odors and stops oil films from forming on surfaces"; filters "up to 500 hours"; versus its own previous model: "28% more airflow", "82% higher suction", "4.6 dB quieter per level" | CFM, dBA, RPM tables. No capture percentage. A "95% of grease particles" figure appears only as an executive's quote in press |
| Oilvent | "World's first pot lid range hood"; "over 90%" oil-fume removal versus "about 75%" for traditional hoods; "42 dB" | None |
| Clones | "Powerful smoke removal", "strong suction", "low noise", "5-layer filter"; the honest ones add "best results at ~4 in; not designed to replace a full-size hood" | Free-air CFM at most |
| Airthereal | "CADR 106 CFM (180 m³/h)" | Borrowed air-purifier metric, no test cited |
| Ninja | Product named "Smokeless"; copy says the system "reduces smoke" | A list of mechanisms, no number |
| Philips | "Up to 80% less smoke*"; UK page: "virtually no smoke" | Footnote names the comparison grill class, the food, the fat content and the batch count |
| Tenergy | "80% less smoke than other indoor electric grills" | None visible |
| PowerXL | "Turbo Speed Smoke Extractor Technology... Virtually No Smoke" | None |
| Yamazen | "Smoke cut about 70%", "oil splatter cut about 85%", "94% smoke cut" | Versus its own hot plate; third-party lab named |
| T-fal | "Reduce up to 74% of odors" | "Active filtration system"; no method visible |

**Pattern.** Three tiers: mechanism only (Ninja), unsupported percentage (clones, Oilvent, PowerXL), and footnoted comparative percentage (Philips, Yamazen, T-fal). Only the third survives a skeptical reviewer.

**Recommended form for PanHalo, once measured:** "Up to N% less smoke in your kitchen*", with a footnote such as "*PM2.5 at 1 m, versus the same uncovered 12-inch skillet, searing two batches of four quarter-pound 80/20 burgers; [instrument]; [lab or protocol]". Add "quieter than a conversation: X dBA at 1 m" and "about X cooks per charge". Avoid "eliminates", "smokeless", "odorless", any CFM figure, and any health or gas-combustion claim.

---

## 12. Replacement-filter pricing and cadence

| Product | Pack price | Per filter | Stated life | Indicative annual cost | Provenance |
|---|---|---|---|---|---|
| AirHood charcoal disc | $17.99 for 5 | $3.60 | about 100 h each | about $9 at 5 h/week | [retail listing] + [my estimate] |
| AirHood honeycomb (regenerable) | $79.99 for 1 | $79.99 | about 624 h between oven regenerations | one-time | [retail listing] |
| Airthereal RH180 set | $16.99 | — | not stated | — | [retail listing] |
| Clones generally | 6–12 carbon pads included in the box | effectively free | — | near zero | [retail listing] |
| Oilvent | not found | — | 20–30 uses (2–3 months) | — | [vendor claim] |
| T-fal Odorless | not found | — | 35–50 sessions (charcoal); 20 (foam) | — | [datasheet] |
| Instant OdorErase | $7.99 for 4 | $2.00 | appliance prompts | under $10 | [retail listing] |
| Hakko A1001 | $24.96–35.15 for 5 | $5–7 | until it turns white | — | [retail listing] |
| FoodCycler carbon | $24.95 for 2 | $12.48 | about 3 months | about $50 | [retail listing] + [my estimate: 4 per year] |
| Ductless hood charcoal | $24.95–39.09 for 2 | $12–20 | 3–6 months | $25–80 | [retail listing] |

**Benchmark conclusions:**

- The norm for small kitchen gadgets is **$2–7 per filter change**. Only installed or premium appliances get $12–20.
- The acceptable annual ceiling looks like **$25–50**. Above that, expect the Oilvent-style objection.
- AirHood shows two workable models: a cheap disposable, and a premium regenerable at four times the price. It does not show strong recurring revenue.
- A defensible PanHalo plan [my estimate]: a 3-pack of cartridges at $19.99–24.99, each good for about 40 cooks, with a washable metal first stage to protect it. At four cooks a week that is about five cartridges, roughly $35–40 a year. That sits at the top of the acceptable range, so the cartridge must visibly contain more than a carbon pad.

---

## 13. Benchmark table

| Product | Type | Price | Through-flow | Noise | Power / battery | Mass | Filtration | Independent efficacy evidence |
|---|---|---|---|---|---|---|---|---|
| AirHood 1 | Open countertop hood | $140–180 | 42 / 58 / 75 CFM | 60 / 68 / 74 dBA | ≤ 6 / 12 / 24 W; 48.8 Wh; 2–8 h | 1.8 kg | Steel mesh + 8 mm carbon disc | Strong on grease, weak on smoke and odor; about 4 of 5 at top speed in one lab assessment; about 20% room reduction in one informal test |
| AirHood 2 PRO | Open countertop hood | $200 (+$45 battery) | 46 / 64 / 83 / 96 CFM | 56 / 63 / 69 / 74 dBA | Pack 4,500 mAh; 50–250 min | about 1.65 kg | Same, or $80 honeycomb carbon | None found |
| Airthereal RH180 | Clone | $70–100 | "106 CFM" | < 60 dBA | 24 W | 1.3 kg | Aluminum mesh + carbon | None |
| CIARRA Hood To Go | Clone | $90–130 | "> 70 CFM" | 65 dB (6.5 sones) | 24 W | 1.35 kg | Aluminum + carbon + polymer | None; maker says effective only on its top speed |
| BREETEE | Clone | $85–100 | "95 CFM" | 50–65 dB | 36 W | 1.27 kg | "5-layer" | None |
| **Oilvent** | **Powered mesh pan lid** | **$75 early bird; $100 average pledge** | not published | "42 dB" | 2x 18650; > 2 h | 0.92 kg | Mesh + PP pad + carbon sponge | None; delivery unverified |
| Odor splatter screen | Passive lid | $15–19 | 0 | 0 | — | about 0.3 kg | Fixed carbon layer | Test kitchen: bacon odor "barely escaped" |
| Ninja Sizzle | Grill, prevention | $70–150 | — | — | mains | — | Perforated lid | Mixed; "not smokeless" with fatty food |
| Ninja Foodi Smart XL | Closed grill | $280–310 | internal | — | mains | — | Mesh splatter shield | "Low-smoke, not smokeless" |
| PowerXL / Cusimax | Grill with downdraft fan | $80–157 | not published | about 55 dB (unverified) | 1,500 W | — | Water tray | Buyers report little smoke; fan failures |
| Yamazen XGRILL PREMIUM | Grill with fan and filter | about $130–145 | not published | not published | mains | — | Filter | Maker: 94% versus own hot plate |
| T-fal Odorless | Fryer with active filter | — | not published | — | 1,800 W | — | Aluminum + charcoal cartridge | Maker: up to 74% odor; users mixed |
| Hakko FA-400 | Solder extractor | $82–90 | 35–39 CFM | 48–51 dB at 1 m | 15–24 W | — | 10 mm carbon foam | Carbon foam widely judged weak on particles |
| PanHalo V1 (for reference) | Powered flat lid | — | 18.5 CFM free-air (catalog) | 48 dBA (catalog) | 3 W; 2x 18650 | "too heavy" | Mesh + foam + 100 µm pad + 2 mm carbon | Never measured |

---

## 14. The positioning gap, and benchmark-derived targets

### 14.1 Where the white space is

| Segment | Price | What it does | What it cannot do |
|---|---|---|---|
| Passive screens, cones, lids | $15–30 | Stop splatter; some cut odor | Stop smoke; stay clear; be renewed |
| Open portable hoods | $60–245 | Pull some grease and steam sideways | Capture a searing plume; run quietly; sit close to a gas flame; store easily |
| Smokeless grills | $80–310 | Avoid making smoke | Use your own pan; sear hard; stay clean without work |
| Powered mesh lid (Oilvent) | $75–100 | Semi-enclosed capture | Seal; filter fine smoke; prove delivery |
| **Unoccupied** | **$79–89** | **Sealed, clear, powered capture on the cook's own pan at real searing heat, with real filtration, quietly** | — |

**The one-line position:** the only product that puts the hood on the pan. Because it encloses the source it needs roughly a tenth of the airflow of a portable hood, so it can be an order of magnitude quieter, run for a week of cooking on one cell, weigh half as much, and still afford real filter media.

**Why incumbents cannot easily follow.** AirHood and the clones are built around a 40–100 CFM fan and a carbon disc at 1–2 m/s; their form factor cannot enclose a pan. Ninja-class grills own the heating element and cannot work with the user's cast iron. Oilvent chose mesh.

**Honest risks to this position.** Oilvent holds the "first" narrative and may hold patents. The basic idea is public domain, so the moat must be execution and measured proof. A CFM-minded shopper will see "10 CFM" as weak next to "106 CFM" unless the story is told in capture and decibels. And the lid lives in a far hotter, greasier place than any product above.

### 14.2 Targets implied by the benchmarks

All [my estimate], for the engineering team to confirm or reject.

| Attribute | Best adjacent value | Suggested V2 target | Reasoning |
|---|---|---|---|
| Noise at 1 m, normal | 56 dBA (AirHood 2 low); 48–51 dB (Hakko); "42 dB" (Oilvent, unverified) | **≤ 42–45 dBA** | More than 10 dB under any portable hood's lowest speed makes "quiet" provable |
| Noise at 1 m, boost | 74 dBA | ≤ 50–52 dBA | Still under their low speed |
| Through-flow | 42–106 CFM, open | 6–13 CFM, enclosed | The working hypothesis; unvalidated by any adjacent data |
| Electrical power | 6–60 W | 2–5 W | 5 L/s x 150 Pa = 0.75 W of air power; at 20–30% fan efficiency that is 2.5–3.8 W |
| Runtime | AirHood 2: 50–250 min. AirHood 1: 2–8 h. Oilvent: > 2 h | ≥ 3 h normal, ≥ 1.5 h boost | One 21700 cell (about 18 Wh) gives about 5 h at 3 W; one 18650 (about 11–12 Wh) gives about 3 h, at 85% conversion |
| Recharge | 150–180 min | ≤ 3 h by USB-C | Parity is enough |
| Mass | Oilvent 0.92 kg all-in; hoods 1.3–1.8 kg | Module ≤ 400 g; whole lid ≤ about 1.3 kg | "Too heavy" is a founder complaint; the dome dominates |
| Price | $75–100 (Oilvent); $60–130 (clones); $245 (cordless AirHood 2) | $79–89 with battery and two cartridges | Market-validated band; battery included is a point of difference |
| Filter change | $2–7; 20–50 uses or about 3 months | ≤ $8; ≥ 40 cooks; indicator | Section 12 |
| Heat rating | Wireless AirHood: no gas | Gas-rated, stated plainly | Differentiator; needs proof |
| Cleaning | Mesh in dishwasher (AirHood, Oilvent, Ninja) | Dome and mesh in dishwasher; module wipe-only, twist-off | Parity plus sealed electronics |

---

## 15. Verdicts on the working hypotheses, from the adjacent-products evidence only

- **H1 (enclosure needs only about 3–6 L/s): supported indirectly, not proven.** Every open device needs 42–106 CFM and still gets partial capture; real hoods need about 200 CFM for 75% capture on front burners; restaurants budget 90–250 CFM per open grill. Oilvent's whole premise is that a semi-enclosed space lets "a small fan" work, and it ran on two 18650 cells for over two hours. No adjacent product publishes an enclosed-lid flow figure, so 6–13 CFM is uncontradicted and unvalidated. Ninja's choice of a perforated lid "to avoid trapping moisture" supports the idea that moisture and sear quality, not capture, set the floor.
- **H2 (mesh, then real particulate filter, then real carbon bed, pull-through): strongly supported on the filter content; no data on the pressure figure.** The category's universal thin-carbon stack is the common factor behind its universal smoke-and-odor complaint. Measured studies show carbon-only recirculation removing about 30% of PM2.5 and losing most of its gas-phase capacity in weeks, while HEPA media took a source-capture device above 90%. AirHood's 41% airflow gain from changing only the carbon element shows how much resistance a dense carbon disc adds at high velocity; large area and low velocity are the way out. Nothing in my sources confirms or refutes 100–250 Pa.
- **H3 (60–100 mm backward-curved centrifugal, 2–5 W): plausible; fan type not evidenced.** Category fans run 3,100–5,200 rpm and 6–60 W for 42–106 CFM. The air-power arithmetic for 5 L/s at 150 Pa lands at 2.5–3.8 W. Published AirHood data confirm the 50·log speed rule, so low tip speed is the right acoustic strategy. No teardown was found to say what fan types incumbents use; Oilvent says "centrifugal" and has a dishwasher-safe impeller, which implies their impeller sits in the dirty airstream — the opposite of the pull-through, clean-fan arrangement proposed here.
- **H4 (single Li-ion cell, USB-C, boost, in the handle, thermal cutoff): supported, with a strong warning.** Oilvent used two removable 18650s; AirHood uses a 3-cell 4,400 mAh pack and forbids gas stoves because of battery heat. A lid-mounted battery is in a worse spot than either. Distance from heat plus a temperature cutoff is the minimum. A removable cell, as Oilvent chose, also lets the whole lid be washed and deserves a serious look.
- **H5 (one centre hole, make-up air washing the dome): not addressed by adjacent products.** Relevant side evidence: visibility matters to cooks (the opaque-screen complaint), and a sealed dome must not trap steam (the Ninja perforated lid). Nobody in the category uses air-wash, so it would be new and must be proven by test.
- **H6 (high-temperature engineering plastics or stainless on the hot side, silicone gaskets): supported in direction.** Incumbent failures are thermal: melting clone housings, a deformed AirHood cowl, a gas-stove ban. Oilvent advertises "V0-grade fire-resistant materials". My sources do not discriminate between the specific candidate resins.

---

## 16. Design implications

1. **Seal the dome and say so.** It is the only structural difference from Oilvent and the physical reason low airflow can work.
2. **Never publish or compete on CFM.** Publish room PM2.5 reduction, decibels at 1 m, and cooks per charge.
3. **Set the noise target at 42–45 dBA at 1 m** and treat it as a hard requirement. It is the category's top complaint and PanHalo's largest structural advantage.
4. **Put a real particulate stage and a real carbon bed in the cartridge.** Design the carbon for tens of milliseconds of contact, not the 2–6 ms the category runs. At 5 L/s, a 200 cm² by 20 mm bed gives about 80 ms.
5. **Size the first-stage grease mesh for a searing load and make it trivially washable.** A greasy hot mesh makes smoke. It protects the expensive stages and therefore the consumable economics.
6. **Design for gas from the start.** Hot-side material, battery distance, temperature cutoff. Then state the rating plainly; no cordless competitor can.
7. **Keep the fan in clean air and detect a stalled fan.** Show clearly that it is running.
8. **Give the filter a life indicator based on fan-hours or cook count,** and state life in cooks.
9. **Price the cartridge at $8 or less and keep it in stock from launch.** Consider a premium regenerable or refillable option later, as AirHood did.
10. **Include the battery in the price** and make one charge last a week of typical cooking.
11. **Keep the dome clear and the module low.** Cooks need to see the food; bulk and height are standing complaints against the category and against V1.
12. **Drop "stand-up hood" mode.** Oilvent already offers it, and lid-scale airflow cannot capture in the open.
13. **Build the claim protocol now:** fixed pan, fixed food and fat content, fixed batches, sensor at a fixed distance, lid on versus lid off. Use an instrument that sees sub-0.3 µm particles, or state the limitation.
14. **Buy two incumbents for teardown** (an AirHood and one clone): measure installed flow and sound, inspect fan type and filter construction, and reuse their filter discs as ready-made test media.
15. **Plan the crowdfunding story around proof and delivery.** Comparable campaigns: $392k from 3,153 backers (AirHood) and $206k from 2,054 backers (Oilvent), average pledges of $100–124.

---

## 17. Open questions and unfinished look-ups

1. **Did Oilvent ship, and how do shipped units perform?** The Kickstarter updates and comments need reading directly.
2. **Consumer Reports' actual AirHood scores** are behind a paywall; I have only a second-hand "about 4 of 5 on high".
3. **Exact removal percentages in the 2024 Berkeley Lab recirculating-hood study**, and what filters those hoods used. This would set a realistic claim ceiling.
4. **AirHood 2 battery voltage and watt-hours; fan type and diameter in any incumbent.** No teardown found.
5. **Installed, not catalog, airflow and noise of the clones.** Needs bench measurement.
6. **How fast a fine particulate filter loads with grease aerosol directly above a searing pan.** No adjacent product runs such media there; this is the main technical unknown behind the consumable plan.
7. **Whether a sealed dome at 6–13 CFM preserves a sear** or steams the food.
8. **Whether baking regenerates grease-loaded carbon usefully and safely** (AirHood's honeycomb claim), and what it smells like in the oven.
9. **Patent landscape beyond the expired Stefanoni patent,** especially any Oilvent filings.
10. **Shopper reaction to a low CFM number** beside clones advertising 70–106 CFM.
11. **Not completed because the search budget ran out:** AMZCHEF specifications, Weller WSA350 specifications, budget solder-extractor specifications, replacement-filter prices for CIARRA, TUCO and BREETEE, and typical universal-lid weights.

---

## 18. Source list

**AirHood:** [Kickstarter](https://www.kickstarter.com/projects/theairhood/airhoodtm) · [Kicktraq](https://www.kicktraq.com/projects/theairhood/airhoodtm/) · [BackerKit](https://www.backerkit.com/projects/theairhood/airhoodtm) · [About Us](https://theairhood.com/pages/about-us) · [EU spec sheet](https://theairhood.eu/products/airhood%C2%AE-single-item) · [AH-01BG manual](https://manuals.plus/airhood/ah-01bg-wireless-portable-kitchen-hood-manual) · [AH-01BU manual](https://manuals.plus/airhood/ah-01bu-wireless-portable-kitchen-hood-manual) · [Amazon-hosted manual PDF](https://m.media-amazon.com/images/I/D190UlPsLkL.pdf) · [AirHood 2 PRO](https://theairhood.com/products/airhood%C2%AE-2-pro-new) · [shop](https://theairhood.com/collections/airhood-shop) · [charcoal filters](https://theairhood.com/products/airhood%C2%AE-charcoal-filters) · [honeycomb filter](https://theairhood.com/products/airhood%C2%AE-2-premium-honeycomb-filter) · [model comparison](https://theairhood.com/blogs/kitchen/choosing-the-right-airhood) · [EU FAQ](https://theairhood.eu/pages/faq) · [press page](https://theairhood.com/pages/press-reviews) · [New Atlas](https://newatlas.com/around-the-home/airhood-portable-range-hood/) · [Homecrux on AirHood 2](https://www.homecrux.com/airhood-2-portable-range-hood/311178/) · [Yanko Design on AirHood 2](https://www.yankodesign.com/2025/04/03/no-chimney-no-problem-airhood-2s-tabletop-portable-design-keeps-your-kitchen-smoke-free/) · [My Modern Met](https://mymodernmet.com/airhood2-portable-range-vent/)

**AirHood reviews:** [Consumer Reports](https://www.consumerreports.org/appliances/range-hoods/airhood-portable-range-hood-review-a1158238055/) · [Gear Patrol](https://www.gearpatrol.com/home/airhood-portable-range-hood-review/) · [Family Handyman](https://www.familyhandyman.com/article/airhood-review/) · [Restech Today](https://restechtoday.com/testing-out-airhood-the-portable-cooking-range-ventilation-hood/) · [Gear Style Mag](https://gearstylemag.com/when-you-dont-have-a-range-hood-theres-airhood-a-review/) · [RV Inspiration](https://rvinspiration.com/kitchen-ideas/airhood-review/) · [Trustpilot](https://www.trustpilot.com/review/theairhood.com)

**Oilvent and lid prior art:** [Kickstarter](https://www.kickstarter.com/projects/1429551207/a-groundbreaking-kitchen-product-crafted-for-your-well-bein) · [Kickstarter FAQ](https://www.kickstarter.com/projects/1429551207/a-groundbreaking-kitchen-product-crafted-for-your-well-bein/faqs) · [BackerKit](https://www.backerkit.com/projects/1429551207/a-groundbreaking-kitchen-product-crafted-for-your-well-bein) · [BackerClub](https://backerclub.co/projects/2175/oilventworlds-unique-portable-range-hood) · [Homecrux](https://www.homecrux.com/oilvent-worlds-first-pot-lid-range-hood/260231/) · [Yanko Design](https://www.yankodesign.com/2024/06/21/this-saucepan-lid-with-a-built-in-chimney-to-filter-fumes-might-be-the-most-brilliant-idea-of-the-decade/) · [Coolthings](https://www.coolthings.com/oilvent-portable-range-hood-and-oil-splatter-guard/) · [Gadgetify](https://www.gadgetify.com/oilvent/) · [Trend Hunter](https://www.trendhunter.com/trends/oilvent) · [US 6,997,975](https://patents.google.com/patent/US6997975) · [America's Test Kitchen splatter screens](https://www.americastestkitchen.com/equipment_reviews/1618-splatter-screens) · [The Kitchn](https://www.thekitchn.com/the-odorabsorbing-splatter-screen-product-review-195873) · [Food Republic on Frywall](https://www.foodrepublic.com/1390505/frywall-shark-tank-now/)

**Clones:** [Airthereal RH180](https://airthereal.com/products/rh180-portable-desktop-range-hood-european-version) · [Airthereal RH180B](https://airthereal.com/products/rh180b-portable-desktop-range-hood-rechargeable) · [CIARRA Hood To Go](https://us.ciarraappliances.com/pages/ciarra-hood-to-go) · [CIARRA blog review](https://www.ciarraappliances.com/blogs/news/portable-cooker-hood-review) · [BREETEE](https://breetee.com/products/breetee-portable-range-hood-1) · [TUCO](https://www.tucohome.com/products/portable-range-hood) · [Alibaba USB mini hoods](https://www.alibaba.com/showroom/portable-usb-charging-desktop-range-hoods_2.html) · [Small Appliances Hub](https://www.smallapplianceshub.com/post/detail/321/)

**Grills:** [SmokyHQ on Ninja Foodi Smart XL](https://www.smokyhq.com/reviews/ninja-foodi-smart-xl-6-in-1/) · [Reviewed on Ninja Foodi Grill](https://www.reviewed.com/cooking/features/ninja-foodi-grill-review-heres-how-it-actually-works) · [SharkNinja Sizzle](https://www.sharkninja.com/ninja-sizzle-smokeless-indoor-grill-griddle/GR101.html) · [Real Homes](https://www.realhomes.com/reviews/ninja-sizzle-smokeless-indoor-grill-and-griddle-review) · [Philips HD6371](https://www.usa.philips.com/c-p/HD6371_94/avance-collection) · [The Kitchn on Philips](https://www.thekitchn.com/philips-indoor-grill-review-23177074) · [The Gadgeteer on Tenergy](https://the-gadgeteer.com/2019/02/26/tenergy-indoor-grill-review/) · [PowerXL reviews](https://www.bestbuy.com/site/reviews/powerxl-smokeless-grill-black/6301169) · [Yamazen XGRILL](https://book.yamazen.co.jp/lp/xgrill/) · [Kakaku on XGRILL](https://news.kakaku.com/prdnews/cd=kaden/ctcd=2124/id=96438/) · [Lifehacker Japan on Iwatani](https://www.lifehacker.jp/2021/05/234290lht-iwatani.html)

**Korean BBQ:** [Eden guide](https://edenrestaurantsupply.com/pages/kbbq-grill-dining-system) · [MEDA downdraft](https://medabbqconcept.com/wholesale-korean-downdraft-bbq-extractor-for-desktop-grilling/) · [RoasterTech](https://www.roastertech.com/bbqtable) · [Cenhot](https://www.cenhot.com/cenhot-smokeless-korean-bbq-grill-downdraft-exhaust-for-restaurant_p251.html)

**Odor-filter appliances:** [T-fal fryer](https://www.t-fal.com/advanced-deep-fryer-3-5-liters.html) · [T-fal support](https://www.services.t-fal.ca/en/instructions-for-use/Products/Electrical-Cooking/Standard-fryer/Odor-Less-Deep-Fryer/csp/8010000642) · [Instant OdorErase filters](https://www.instanthome.com/product/instant-appliances/accessories/vortex/6-quart-odorerase-air-filters-set-4) · [Homes & Gardens](https://www.homesandgardens.com/reviews/instant-vortex-plus-6-in-1-air-fryer-with-clearcook-and-odorerase-review) · [Vitamix FoodCycler filters](https://www.vitamix.com/us/en_us/shop/foodcycler-replacement-filters) · [Bosch carbon filter guidance](https://www.bosch-home.com/us/owner-support/get-support/support-selfhelp-how-often-do-you-change-carbon-filter) · [Proline](https://prolinerangehoods.com/blog/how-often-replace-kitchen-hood-filters/)

**Fume extractors and ashtrays:** [Hakko FA-400 spec](https://www.hakko.com/english/products/hakko_fa400_spec.html) · [Pololu](https://www.pololu.com/product/2794) · [Hisco](https://www.hisco.com/Product/FA400-04-3021) · [GoToPAC A1001](https://gotopac.com/hakko-a1001.html) · [Zoro A1001](https://www.zoro.com/hakko-replacement-filter-for-fa-400-pk5-a1001/i/G8816771) · [Berkeley Lab smokeless ashtrays](https://eta-publications.lbl.gov/publications/effectiveness-smokeless-ashtrays)

**Science and standards:** [AIVC, recirculation hood efficiency](https://www.aivc.org/resource/efficiency-recirculation-hoods) · [Berkeley Lab 2024 recirculating hoods](https://eta-publications.lbl.gov/publications/air-pollutant-exposure) · [Berkeley Lab capture efficiency](https://www.osti.gov/biblio/1048291) · [Berkeley Lab microwave hoods](https://eta-publications.lbl.gov/publications/measured-performance-over-range) · [Energy Code Ace](https://energycodeace.com/site/custom/public/reference-ace-2019/Documents/46indoorairqualityandmechanicalventilation.htm)
