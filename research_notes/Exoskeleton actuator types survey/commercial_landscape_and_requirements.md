# Exoskeleton Actuator Types: Commercial Landscape, Joint Requirements, Safety

Research note (compiled 2026-11-28). Method note: WebFetch could not reach several primary hosts in this session (cambridge.org, pmc.ncbi.nlm.nih.gov, apps.dtic.mil, hypershell.tech were all blocked by the network allowlist). Most findings therefore come from search-result snippets of the cited pages, not full-text reads. Values marked **[BK]** come from the researcher's background knowledge, not from a retrieved source. Verify them before relying on them.

---

## Which actuator architectures dominate commercial exos in 2024–2026 and why?

### Takeaway
There are two families. (1) Medical and full-leg exos (Ekso, ReWalk, Indego, Atalante, HAL) use brushless DC motors with high-ratio reducers, usually harmonic drives, at the hip and knee. Torques are roughly 40–80 Nm peak. (2) The 2024–2026 consumer hip/knee assist wave (Hypershell, Dnsys, Samsung Bot Fit, Skip MO/GO) uses compact, low-ratio, backdrivable "quasi-direct-drive" style motor modules. Torques are about 10–40 Nm, at about 2–3.5 kg total system mass. Pneumatics (Roam) and cable/Bowden soft exosuits (Harvard/ReWalk ReStore) are niche. Hydraulics appear in heavy full-body industrial suits; Sarcos Guardian XO is discontinued. Passive spring devices (Ottobock Paexo, suitX, EksoVest) dominate industrial upper-body support.

### Device table (A)

| Device | Joints actuated | Actuator / transmission | Torque / force | Mass | Battery | Price | Source |
|---|---|---|---|---|---|---|---|
| Hypershell X Pro / Pro S | Hip flexion/extension (2 motors, bilateral) | Electric motor module, ~300 g per motor. Gearbox not disclosed | Max motor torque 18 Nm (Pro S spec); one Hypershell page lists 32 Nm for an X model (unresolved); 800 W max output | ~2.0 kg excl. battery (X Pro) | 72 Wh, 5000 mAh, ~400 g removable; up to 17.5 km "Eco 30" | n/a in retrieved sources | [ISPO spec PDF](https://munichexhibitors.ispo.com/download/1121_11_3_16702_3_1_157/ispo-munich_hypershell-product-specspdf.pdf), [Wellbots listing](https://www.wellbots.com/es/products/hypershell-x-pro-s-ai-powered-hip-exoskeleton-800w-up-to-17-5-km-range-black), [AU specs](https://au.hypershell.tech/pages/specs), [Wareable on S series (titanium frame)](https://www.wareable.com/wearable-tech/hypershell-x-series-max-ultra-pro-s-hyperintuition-exoskeleton), [New Atlas Ultra](https://newatlas.com/outdoor-gear/hypershell-ultra-most-powerful-exoskeleton) |
| Dnsys X1 / X1 Carbon / Carbon Pro | Hip (bilateral) | Electric motor, ~894–900 W rated | 40 Nm (New Atlas says "30 lb-ft (40 Nm)", which is inconsistent: 30 lb-ft = 40.7 Nm, so the figures agree) | 1.6 kg base; 2.09 kg with battery | 2400 mAh 14.4 V (~35 Wh) Li-ion, hot-swappable; 20–30 km claimed | $599 (launch), Carbon $1,299, Carbon Pro $1,899 list | [New Atlas](https://newatlas.com/outdoors/dnsys-x1-all-terrain-exoskeleton), [Notebookcheck](https://www.notebookcheck.net/Dnsys-X1-Carbon-Pro-exoskeleton-hands-on.1167273.0.html), [Yanko Design](https://www.yankodesign.com/2024/05/10/this-599-exoskeleton-gives-your-legs-superhuman-powers-while-helping-you-save-50-energy/amp/), [Wareable review](https://www.wareable.com/wearable-tech/dnsys-x1-exoskeleton-review) |
| Skip × Arc'teryx MO/GO | Knee (bilateral), assists ascent (concentric) and descent (eccentric) | Battery motor module on carbon-fibre cuffs in Gamma pants. Torque not published | "40% boost" to leg muscles (manufacturer claim) | <2 lb per leg motor; ~7 lb (3.2 kg) total | Swappable per-module battery, ~3 h | ~$5,000; ship date late 2025 per GearJunkie vs 2026 per Tom's Guide (conflict) | [Dezeen](https://www.dezeen.com/2024/08/01/mo-go-arcteryx-skip-hiking-trousers/), [GearJunkie](https://gearjunkie.com/apparel/arcteryx-skip-mogo-exoskeleton-pants), [Tom's Guide](https://www.tomsguide.com/wellness/fitness/i-tried-the-arcteryx-electric-powered-pants-and-i-never-felt-more-like-a-cyborg), [Amer Sports](https://amersports.com/newsroom/arcteryx-and-skip-collaborate-to-launch-the-worlds-first-powered-pants) |
| Samsung GEMS-H / Bot Fit | Hip (2 motors, single battery) | Electric motor. FDA 510(k) K213452 (2022) | GEMS-H max 12 Nm ±15%; Bot Fit typically max 10 Nm, angle-dependent | GEMS-H 2.1 kg (4.7 lb); Bot Fit 2.9 kg (different sources) | Single rechargeable; capacity not found | n/a | [FDA K213452](https://www.accessdata.fda.gov/cdrh_docs/pdf21/K213452.pdf), [Bot Fit study (Research Square)](https://www.researchsquare.com/article/rs-4714708/v1), [PMC11665193](https://pmc.ncbi.nlm.nih.gov/articles/PMC11665193/), [GEMS-H IFU (FCC)](https://fcc.report/FCC-ID/2at8ygemsh37/4951099.pdf) |
| Ekso Indego (ex-Parker) | Hip + knee, bilateral (4 powered DoF) | BLDC + reducer (details not retrieved) | 40 Nm (secondary citation); 0.30 kg/Nm weight-to-torque | n/a retrieved | n/a | n/a | [Oyama & Ikeda 2025, SAGE](https://journals.sagepub.com/doi/10.1177/10554181241311689) |
| ReWalk Personal 6.0 | Hip + knee, bilateral | Electric motors at hip/knee. No motor/gear data found | n/a | n/a | n/a | n/a | [RG high-torque exo paper (mentions ReWalk hip+knee actuation)](https://www.researchgate.net/publication/390207514_Mechatronics_Development_and_Control_of_a_Lower_Limb_Exoskeleton_With_High-Torque_Assistance) |
| Wandercraft Atalante / Atalante X / Personal Exoskeleton | 12 actuated DoF (hip 3, knee 1, ankle 2 per leg), self-balancing, crutch-free | Brushless servo actuators (indirect: inherited by Calvin-40 humanoid) | n/a | 75 kg (aggregator only, unreliable); Atalante X reported ~half predecessor's weight | n/a | n/a | [Exoskeleton Report](https://exoskeletonreport.com/product/atalante/), [FDA K250904 (Oct 2025)](https://www.accessdata.fda.gov/cdrh_docs/pdf25/K250904.pdf), [humanoid.guide Calvin-40](https://humanoid.guide/product/calvin-40/), [humanoid-index (weight)](https://humanoid-index.pages.dev/robots/atalante) |
| Sarcos Guardian XO (discontinued 2024) | Full body, 24 powered DoF | Electric (force-sensor follow, "Get-Out-of-the-Way" control). Actuator internals not found | Lifts ~200 lb (90 kg); feels like ~10 lb | n/a | Hot-swappable Li-ion; 3 packs per one spec sheet; "pair of 12 lb, 500 Wh" packs per another; 2–8 h | RaaS ~$100k/yr (community wiki, verify) | [IEEE Spectrum](https://spectrum.ieee.org/amp/sarcos-guardian-xo-powered-exoskeleton-2650279406), [iFixit](https://www.ifixit.com/Device/Guardian_XO), [GE Reports](https://www.ge.com/news/reports/xo-rbitant-strength-electric-exoskeletons-give-wearers-strength-forklift-gentler-touch), [Robot Report](https://www.therobotreport.com/rbr50-company/sarcos-robotics-commercializes-guardian-xo-full-body-exoskeleton-for-industrial-use/) |
| German Bionic Apogee+ (successor of Cray X) | Hip/lumbar (active lift support) | Electric motors at hip; pushes on thighs | Up to 30 kg (66 lb) lifting support | n/a | n/a | n/a | [Exoskeleton Report](https://exoskeletonreport.com/?p=9425) |
| Roam Robotics Ascend / Forge | Knee | **Pneumatic** inflatable actuators (fabric bladders) | n/a | "lightweight" | n/a | n/a; FDA Class I registered | [Robotics 24/7](https://www.robotics247.com/article/roam_robotics_relies_air_flexible_affordable_wearable_robots), [Robotics & Automation News](https://roboticsandautomationnews.com/2021/05/07/roam-robotics-launches-smart-knee-a-robotic-partial-exoskeleton/43111/), [Roam patents (Justia)](https://patents.justia.com/assignee/roam-robotics-inc) |
| Harvard soft exosuit → ReWalk ReStore | Ankle plantarflexion/dorsiflexion (hemiparetic), hip in research | Waist-mounted motor + **Bowden cables** to textile anchors | n/a retrieved | n/a | n/a | n/a | [US9351900 (uspto.report)](https://uspto.report/patent/grant/9351900), [US11464700](https://patents.google.com/patent/US11464700) |
| Stanford/CMU Collins ankle exo emulator | Ankle plantarflexion | Off-board motor + Bowden cable tether (emulator) | Peak torque optimized per user (value not retrieved) | n/a | tethered | research | [Zhang et al. 2017 PDF](https://jychennk.github.io/papers/Zhang%20et%20al_2017_Human-in-the-loop%20optimization%20of%20exoskeleton%20assistance%20during%20walking.pdf) |

**Not retrieved (gaps):** EksoNR, EksoVest, Cyberdyne HAL, Honda Walking Assist, Ottobock Paexo/suitX, Myomo MyoPro, Panasonic/Atoun, Hyundai H-WEX, Fourier ExoMotus, Unitree-based exos, and most other Chinese consumer exos. See Gaps.

### Cited Findings
- A 2019 review of 52 compliant lower-limb exoskeletons found series elastic actuators (SEAs) were the most common compliant choice, used in 31 devices. — [Springer JNER 2019](https://link.springer.com/doi/10.1186/s12984-019-0517-9)
- A scoping review (Robotica 2025) states that traditional harmonic-drive designs still dominate the exoskeletons on the market. — [Cambridge Robotica scoping review](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/686AF3C548FC49C0D261DF9D4C3AE4F7/S0263574725000220a.pdf/div-class-title-a-scoping-review-on-lower-limb-exoskeleton-actuation-s-description-and-characteristics-div.pdf) (snippet only; full text not reachable)
- A 2025 Sensors review argues that non-elastic quasi-direct actuation is more promising than elastic/harmonic-drive actuation for exoskeletons, citing dynamic performance and low weight. It notes the drive joint accounts for most exo weight and largely sets its dynamics. — [MDPI Sensors 25(13):4016](https://www.mdpi.com/1424-8220/25/13/4016)
- QDD uses a high-torque-density motor with a low gear ratio (e.g., 8:1) for high backdrivability and bandwidth. — [arXiv 2004.00467](https://arxiv.org/pdf/2004.00467); a QDD knee exo for squatting is described in [arXiv 1902.07106](https://arxiv.org/pdf/1902.07106)
- SEAs absorb impact and can lower peak motor power, but add mass and complexity and limit bandwidth. A hip-exo comparison of conventional, SEA, and QDD found SEAs trade bandwidth for compliance. — [UWaterloo ref](https://uwaterloo.ca/motion-research-group/references/energy-efficient-actuator-design-principles-robotic-leg), [NSF PAR 10175525](https://par.nsf.gov/servlets/purl/10175525)
- A hip-exo patent describes a 100:1 transmission giving ~40 Nm continuous and ~80 Nm peak output. — [US 12076289 "Hip exoskeleton"](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/12076289)
- One research exo limits hip/knee peak torque to 36 Nm to protect its harmonic drive. BLEEX (Berkeley) used a 160:1 harmonic drive. — [Search snippets, RG paper](https://www.researchgate.net/publication/390207514_Mechatronics_Development_and_Control_of_a_Lower_Limb_Exoskeleton_With_High-Torque_Assistance), [UC Berkeley thesis](https://escholarship.org/content/qt0p24g6v0/qt0p24g6v0.pdf)
- Backdrivable actuators with energy regeneration are an active research direction (Michigan Locolab, Nesler/Gregg RA-L 2022). — [Locolab RAL 2022](https://locolab.robotics.umich.edu/documents/NeslerGregg-RAL2022.pdf), [bioRxiv 2022](https://www.biorxiv.org/content/10.1101/2022.06.13.495983v1.full.pdf)

### Patents (key, retrieved)
- **US 9,351,900 B2**, "Soft exosuit for assistance with human motion", granted 2016-05-31. Assignee: President and Fellows of Harvard College. Inventors: Walsh, Asbeck, Galiana, Ding, Dyer, Larusson, Quinlivan, Schmidt, Wagner, Wehner. Continuation **US 11,464,700** (active); EP **3 194 769**. — [uspto.report](https://uspto.report/patent/grant/9351900), [Google Patents US11464700](https://patents.google.com/patent/US11464700), [EPO](https://data.epo.org/publication-server/rest/v1.2/patents/EP3194769NWA2/document.html)
- **US 12,076,289**, "Hip exoskeleton" (100:1 transmission, ~40/80 Nm). — [USPTO PDF](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/12076289)
- **US 11,642,271**, "Modular and minimally constraining lower limb exoskeleton for enhanced mobility and balance augmentation". — [USPTO PDF](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/11642271)
- Roam Robotics pneumatic exo patent portfolio. — [Justia assignee list](https://patents.justia.com/assignee/roam-robotics-inc)
- Related EP application (exo, Google patentimages): [EP3777677A2](https://patentimages.storage.googleapis.com/ff/2a/95/6139e6d2a0ddc5/EP3777677A2.pdf) (contents not reviewed)

### Inferences
- Consumer devices put out 10–40 Nm from about 300 g motors, at 2–3.5 kg total. That points to low-ratio (roughly 6:1–10:1 planetary) QDD-style or moderate-ratio reducers. Pure harmonic drives at 100:1+ would make backdriving uncomfortable for unpowered walking. Teardown confirmation was not found, so this is inference.
- Assist-only consumer exos win on cost and mass because they only need a fraction of biological torque at the hip (about 10–20% of a ~1 Nm/kg peak). Full-paraplegic exos (Ekso/ReWalk/Atalante) need near-100% torque plus position control, so they use high-ratio reducers. Industrial upper-body exos mostly skip motors entirely and use passive springs.
- Hydraulic full-body augmentation (Sarcos lineage, BLEEX) has largely exited the market. Sarcos XO was discontinued in 2024.

### Gaps
- No teardown with motor part numbers or gear ratios found for Hypershell, Dnsys, Samsung, or Skip.
- Not retrieved: EksoNR/EksoVest, Cyberdyne HAL (BK: BLDC + harmonic at hip/knee, EMG-based "Cybernic Voluntary Control"), Honda Walking Assist (BK: ~2.7 kg, hip flat-motors, discontinued), Ottobock Paexo/suitX (BK: passive springs), Myomo MyoPro (BK: EMG-driven elbow/hand brace), Panasonic/Atoun (BK: lumbar motor assist, Atoun closed ~2022), Hyundai H-WEX/X-ble, Fourier ExoMotus, Unitree-based exos, other Chinese 2024–2026 consumer exos. All BK items are unverified.
- Hypershell peak torque is conflicting (18 vs 32 Nm by model). Sarcos battery configuration is conflicting.
- Patents for Hypershell, Dnsys, Skip, Samsung, Cyberdyne, Sarcos, and Wandercraft were not retrieved. Search Google Patents by assignee.

---

## What torque/speed/power should a DIY actuator target per joint for assist vs augmentation?

### Takeaway
Retrieved data is partial. Commercial assist devices give the practical anchors: hip assist at 10–18 Nm (Samsung, Hypershell) up to 40 Nm (Dnsys, Indego). A research estimate puts full mobilization at about 60 Nm (hip) and 40 Nm (knee). Patented hip designs run about 40 Nm continuous and 80 Nm peak. A DIY build should target about 15–30 Nm peak at the hip for walking/hiking assist, and 40–80 Nm peak at the hip/knee if it must carry most of the biological load. Ankle assist torque must be applied with a fast rise and precise timing; the Collins optimization tuned peak magnitude, timing, rise time and fall time.

### Cited Findings
- Estimated maximum torque to mobilize the hip is 60 Nm and the knee 40 Nm (paraplegic-type full assistance). — [search snippet, RG high-torque exo paper](https://www.researchgate.net/publication/390207514_Mechatronics_Development_and_Control_of_a_Lower_Limb_Exoskeleton_With_High-Torque_Assistance)
- Commercial hip-assist torque levels: GEMS-H 12 Nm max; Bot Fit ~10 Nm; Hypershell Pro S 18 Nm; Dnsys 40 Nm; Indego 40 Nm. — sources in table above
- Stair ascent requires more positive joint peak power and work at the hip, knee and ankle than level walking. Stair descent requires more negative peak power (knee and ankle). — [PMC9219291 / related stair study](https://pmc.ncbi.nlm.nih.gov/articles/PMC9219291)
- Knee extension moment first peak in stair ascent is about 1.41 Nm/kg (McFadyen & Winter, 22 × 28 cm stair). Table extract was garbled; treat as provisional. — [PMC7160724 table 8](https://pmc.ncbi.nlm.nih.gov/articles/PMC7160724/table/tab8)
- Stair ascent maximum extensor moments: 8.5% (hip) and 15.6% (knee) BW·LL at loading response, and 19.4% BW·LL at the ankle. — [same search result set](https://pmc.ncbi.nlm.nih.gov/articles/PMC4191118)
- Older adults' knee extension power on stairs: 1.0 ± 0.9 W/kg ascent, 0.3 ± 0.2 W/kg descent. — [search snippet](https://pmc.ncbi.nlm.nih.gov/articles/PMC7805781)
- A review of joint demands for wearable robotics found that sportive movements (running, jumping) have the highest angular velocity, acceleration, moment and power requirements. — [PMC7160724](https://pmc.ncbi.nlm.nih.gov/articles/PMC7160724)
- A Winter-derived DTIC report tabulates peak moments and powers for walking, running at several speeds, and stair ascent. — [DTIC ADA408684](https://apps.dtic.mil/sti/tr/pdf/ADA408684.pdf) (not readable in session)
- Zhang et al. 2017 (Science): human-in-the-loop optimized ankle exo torque (4 parameters: peak torque, peak timing, rise time, fall time) cut metabolic cost 24.2 ± 7.4% vs zero torque (n = 11). The prior hand-tuned bilateral best was 14.5%. One subject reached 33% with both ankles. — [Zhang 2017 PDF](https://jychennk.github.io/papers/Zhang%20et%20al_2017_Human-in-the-loop%20optimization%20of%20exoskeleton%20assistance%20during%20walking.pdf), [EurekAlert](https://www.eurekalert.org/news-releases/771991)
- Ding et al. 2018 (Science Robotics), hip exosuit HIL optimization: more than 60% improvement in metabolic reduction over prior hip-extension-only devices. — [Harvard Biodesign PDF](https://biodesign.seas.harvard.edu/resource/pdf-184)
- Apogee+ lumbar/hip device: up to 30 kg of lift support. Guardian XO: 90 kg payload. — table sources

### Inferences (with background-knowledge reference values; verify against Winter, *Biomechanics and Motor Control of Human Movement*, 4th ed., 2009)
Peak values below are **[BK]**, approximate, for a ~75–80 kg adult. They are not from retrieved sources.

| Joint | Task | Peak moment | Peak ang. velocity | Peak power |
|---|---|---|---|---|
| Hip | Walking 1.3 m/s | ~1.0–1.2 Nm/kg (~80–95 Nm) | ~3–4 rad/s | ~1 W/kg (~80 W) |
| Hip | Running 3–4 m/s | ~2–3 Nm/kg | ~6–8 rad/s | ~5–10 W/kg |
| Hip | Stair ascent | ~1.0–1.3 Nm/kg | ~3 rad/s | ~1.5 W/kg |
| Knee | Walking | ~0.5–1.0 Nm/kg | ~5–6 rad/s (swing) | ~0.5–1 W/kg (mostly negative) |
| Knee | Stair ascent | ~1.2–1.4 Nm/kg (consistent with 1.41 cited) | ~3–4 rad/s | ~2 W/kg |
| Knee | Sit-to-stand / squat lift | ~1–1.5 Nm/kg | ~2–3 rad/s | ~1–2 W/kg |
| Ankle | Walking | ~1.4–1.6 Nm/kg (~110–125 Nm) | ~4–5 rad/s | ~3–4 W/kg (~250–300 W push-off) |
| Ankle | Running | ~2.5–3 Nm/kg | ~10+ rad/s | ~10+ W/kg |
| Lumbar (L5/S1) | Lifting 10–15 kg from floor | ~200–300 Nm | ~1–2 rad/s | ~100–300 W |
| Shoulder | Overhead work (holding arm + tool) | ~10–30 Nm static | low | low (passive springs suffice) |
| Elbow | Lifting 5–10 kg | ~30–60 Nm | ~3–6 rad/s | ~50–100 W |

DIY target suggestions (inference):
- **Assist (10–30% of biological):** Hip about 10–30 Nm peak, ≥ 4–6 rad/s, 50–150 W per side (matches Samsung/Hypershell/Dnsys). Knee about 10–30 Nm (MO/GO-class). Ankle about 15–40 Nm (≈ 0.2–0.5 Nm/kg), delivered through cable or a lever. Lumbar about 30 kg-equivalent lift support (Apogee+ class) or passive springs. Backdrivability (gear ratio ≤ ~10:1) matters more than peak torque.
- **Augmentation / full power (≈100%+):** Hip/knee 80–150 Nm peak, ankle 120–200 Nm, 300+ W per joint for walking (much more for running). That is beyond hobby QDD modules, and a frame that carries body weight is needed. Practically this means harmonic, cycloidal or ball-screw stages at 50–160:1, which lose backdrivability, and it is a very high safety risk for DIY.

### Gaps
- Full Winter tables, the DTIC report, and the PMC review (with exact Nm/kg, rad/s, W/kg per task) could not be read because those hosts were blocked. The values in the inference table are unverified background knowledge.
- Peak torque values from Zhang 2017 (Nm/kg) were not retrieved (supplement: [Zhang 2017 SM](https://jychennk.github.io/papers/Zhang%20et%20al_2017_SM.pdf)).
- No primary source was retrieved for upper-body (shoulder/elbow) or lumbar requirement numbers.

---

## Which patents cover the dominant designs? (and safety/standards notes for a DIY build)

### Takeaway
The best-documented foundational patent family retrieved is Harvard's soft exosuit (US 9,351,900 / US 11,464,700 / EP 3 194 769). Consumer hip-exo makers' patents were not retrieved. On safety, ISO 13482:2014 (personal care robots, "physical assistant" type) is the applicable non-medical standard; it was confirmed in 2020 and is still current. It does not cover medical exos (FDA 21 CFR 890.3480 / 510(k) applies to those), and it admits that no internationally recognized injury/pain thresholds exist for impact.

### Cited Findings
- Patents: see the patents list in section 1. Harvard soft exosuit US 9,351,900 (granted 2016-05-31, President and Fellows of Harvard College); continuation US 11,464,700 is active. — [uspto.report](https://uspto.report/patent/grant/9351900), [Google Patents](https://patents.google.com/patent/US11464700)
- ISO 13482:2014 specifies requirements for inherently safe design, protective measures, and information for use of personal care robots, including the "physical assistant robot" type. It excludes robots as medical devices. Last reviewed and confirmed in 2020. — [ISO 53820](https://www.iso.org/standard/53820.html), [BSI summary](https://knowledge.bsigroup.com/products/robots-and-robotic-devices-safety-requirements-for-personal-care-robots)
- ISO 13482 contains clauses on robot stopping, safety-related speed control, environmental sensing, and (per a DIN TOC) safety-related force control. It states that "no exhaustive and internationally recognized data (e.g. pain or injury limits) exist" for impact hazards. ISO/TS 15066:2016 (collaborative robot body-region force/pressure limits) is listed as related. — [ANSI preview](https://webstore.ansi.org/preview-pages/ISO/preview_ISO+13482-2014.pdf), [DIN TOC](https://www.din.de/de/mitwirken/normenausschuesse/nam/veroeffentlichungen/wdc-beuth:din21:201686627/toc-2100451/download)
- US medical powered exos are regulated under 21 CFR 890.3480 (powered lower extremity exoskeleton) via 510(k), e.g., Atalante X K250904 (Oct 2025) and Samsung GEMS-H K213452. — [FDA K250904](https://www.accessdata.fda.gov/cdrh_docs/pdf25/K250904.pdf), [FDA K213452](https://www.accessdata.fda.gov/cdrh_docs/pdf21/K213452.pdf)
- Example of manufacturer software torque cap: GEMS-H max 12 Nm ±15%, which "will not be reached in all cases". A research exo caps peak torque at 36 Nm to protect its harmonic drive. — [FDA K213452](https://www.accessdata.fda.gov/cdrh_docs/pdf21/K213452.pdf), [RG paper snippet](https://www.researchgate.net/publication/390207514_Mechatronics_Development_and_Control_of_a_Lower_Limb_Exoskeleton_With_High-Torque_Assistance)

### Inferences (DIY safety checklist, derived from the above plus good practice; not normative text)
- **Hardware mechanical end-stops** inside anatomical ROM, as well as software limits. [BK] Typical human ROM is about hip −20° to +120°, knee 0° to 135° flexion with no hyperextension, ankle −20° dorsi to +50° plantar, elbow 0–145°.
- **Torque limit in firmware and hardware.** Current limit on the motor driver, sized to the assist target (e.g., ≤ 20–30 Nm hip for assist). Consider a slip clutch or torque-limiting coupling.
- **Speed limit** (ISO 13482 "safety-related speed control") and rate-of-change limits on commanded torque.
- **Emergency stop:** a wearer-reachable, hardwired switch that cuts motor power (a Category 0 or 1 stop in IEC 60204-1 terms [BK]). Plus a watchdog that drops to zero torque on sensor or comm fault. Backdrivable (low-ratio) actuators fail safer because the user can still move when the device is unpowered.
- **Battery safety:** BMS with over-current and over-temperature protection. Hot-swap designs (Dnsys, Hypershell, Skip) show packs of roughly 35–72 Wh are enough for hours of hip assist.
- Because ISO 13482 admits there are no validated impact/injury limits, conservative torque caps and staged testing are the only sound basis for a DIY build. Start at a few Nm and test on a bench rig before wearing it.

### Gaps
- The exact ISO 13482 stop categories, performance levels (ISO 13849 PL), and numeric limits require the paid standard. ISO/TS 15066 body-region force limits were not retrieved.
- Any 2025–2026 revision of ISO 13482 is unconfirmed; the DIN TOC hints at a newer draft. ASTM F48 exoskeleton standards (e.g., F3427 and related) were not researched.
- Patents for Hypershell, Dnsys, Skip/Arc'teryx, Samsung (GEMS), Cyberdyne (HAL), Sarcos, Ekso, ReWalk, and Wandercraft were not retrieved. A Google Patents assignee search is recommended.
