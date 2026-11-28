# Fluidic Actuators for Wearable Exoskeleton / Powered-Suit Joints

Research note (Nov 2026). Scope: hydraulic cylinders and vane motors, EHAs, pneumatic cylinders, PAMs (McKibben, pleated, Festo), pouch motors and Peano-HASEL, soft pneumatic actuators (PneuNets, fiber-reinforced, textile), vacuum actuators (FOAM/origami), and power sources.

Method caveat: this session's network blocked direct page fetches (patents.google.com, arxiv.org, ncbi.nlm.nih.gov, robotics247.com, flore.unifi.it all failed DNS). **All cited findings come from search-engine result summaries of the linked pages, not from full-text reads.** Numbers should be spot-checked against the originals. Anything from background knowledge without a confirmed source is labeled "UNVERIFIED" and kept in Inferences or Gaps.

---

## Q1. Per-type fact sheets: principle, force/power density, speed, efficiency, compliance, cost, noise, printability, open designs, joint fit

### Takeaway
Pneumatic PAMs and soft pneumatic/vacuum actuators offer very high actuator-only specific power (origami muscles >2 kW/kg; McKibben about 400–600 kPa giving 20–30% contraction), natural compliance and low cost. Their weaknesses are low efficiency, noise, nonlinear control and the weight of the air supply. Hydraulics and EHAs give the highest force density and stiffness and are best for heavy-load suits (Sarcos XOS). They are hard to print, though, and carry leak and pressure hazards. For a home FDM printer, the realistic options are TPU bellows and vacuum actuators, which have demonstrated thousands to about 21,500 cycles.

### Cited Findings

**Hydraulic (cylinders, vane motors) and full hydraulic exos**
- The Raytheon/Sarcos XOS 2 (2010) weighed about 95 kg, compared with 88 kg for XOS 1. It was claimed to be 40% stronger and to use 50% less power than XOS 1. It was powered by an internal-combustion engine driving the hydraulics, and the tether limited its range — [IEEE Spectrum](https://spectrum.ieee.org/at-work/innovation/raytheon-sarcoss-exoskeleton-nears-production); [The Register](https://www.theregister.co.uk/2010/09/28/xos_2/); [Army Technology](https://www.army-technology.com/projects/raytheon-xos-2-exoskeleton-us/)
- Lithium-ion batteries were avoided on XOS 2 because of perceived risk to the wearer, so it used an IC engine with a tethered electrical supply — [Army Technology](https://www.army-technology.com/projects/raytheon-xos-2-exoskeleton-us/)
- The reported ratio of actual to perceived weight rose from 6:1 (XOS 1) to 17:1 (XOS 2). These are company claims, not independent measurements — [Popular Science](https://www.popsci.com/technology/article/2010-09/real-life-iron-man-suit-gets-sequel)
- The successor Guardian XO is described as fully electric, untethered and battery-powered (swappable packs). It lifts about 200 lb (90 kg) and draws about 500 W while carrying 160 lb at 3 mph. Runtime figures conflict (2 h vs. "up to 8 h") — [The Robot Report](https://www.therobotreport.com/sarcos-robotics-begins-delivery-of-guardian-xo-exoskeletons/); [GE Reports](https://www.ge.com/news/reports/xo-rbitant-strength-electric-exoskeletons-give-wearers-strength-forklift-gentler-touch); [IEEE Spectrum](https://spectrum.ieee.org/amp/sarcos-guardian-xo-powered-exoskeleton-2650279406)
- One product directory lists the Guardian XO as "Discontinued 2024". This is unverified and is the only source found — [New Equipment Digest](https://www.newequipment.com/product-directory/safety/ergonomics/exoskeletons/product/55119986/72701-guardian-xo-full-body-exoskeleton-from-sarcos-robotics)
- A Bridgestone/Tokyo Tech hydraulic McKibben muscle (2017) runs at 5 MPa, against 0.3–0.6 MPa for pneumatic McKibbens. The developers claim a strength-to-weight ratio 5–10x that of electric motors and hydraulic cylinders (developer claim) — [Tokyo Tech News](https://www.titech.ac.jp/english/news/2017/037286); [PR PDF](https://www.titech.ac.jp/english/news/pdf/tokyotechpr_en_suzumori_20170126.pdf)

**Electro-hydrostatic actuators (EHA)**
- An EHA removes the central fluid supply and valves, which makes it potentially lighter, more efficient and simpler. The U. Twente PREHydrA is a passive-return EHA for knee gait restoration, built from custom and small commercial parts as a "high force density, remote actuator" — [U. Twente PREHydrA](https://research.utwente.nl/en/publications/design-control-and-evaluation-of-the-electro-hydrostatic-actuator/); [U. Twente hydrostatic actuation for wearables](https://research.utwente.nl/en/publications/hydrostatic-actuation-for-wearable-robotics/)
- Lee et al. built a polycentric knee exoskeleton with an electro-hydraulic actuator and report better efficiency and a higher power-to-weight ratio than electromechanical actuation (exact numbers not retrieved) — [Lee et al., PMC6982713](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC6982713/)
- A Politecnico di Torino linear EHA knee-prosthesis rig met its control targets, with "potential to outperform electro-mechanical actuation in efficiency" — [PoliTo](https://iris.polito.it/bitstream/11583/2871344/2/v5.pdf)
- A U. Tokyo thesis notes that existing miniature backdrivable EHAs have limited torque density, so EHA torque density remains a research problem — [U. Tokyo thesis](https://repository.dl.itc.u-tokyo.ac.jp/record/2001637/files/A35494.pdf)
- A typical knee-exo design target is 100 Nm peak torque, sized for sit-to-stand from a low chair — [arXiv 2207.02619](https://arxiv.org/pdf/2207.02619.pdf)

**Pneumatic artificial muscles (McKibben / Festo / Bridgestone)**
- Typical McKibben operation is 400–600 kPa with 20–30% contraction — [MDPI Actuators 14(12):582, 2025](https://www.mdpi.com/2076-0825/14/12/582)
- A thin McKibben-type muscle produced about 38 N at 0.5 MPa and 30% strain — [arXiv 2404.19077](https://arxiv.org/pdf/2404.19077)
- The Festo DMSP-40-120N fluidic muscle gives a theoretical 6,000 N at 6 bar, maximum contraction 25% of nominal length (120 mm nominal, 0–30 mm stroke), operating pressure 0–0.6 MPa and maximum freely suspended load 250 kg. Self-weight is not on the datasheet. The DMSP-20 lists 178 g of additional weight per metre of length — [Festo datasheet 8114530](https://www.festo.com/us/en/a/download-document/datasheet/8114530); [RS datasheet](https://docs.rs-online.com/ac95/A700000013130190.pdf)
- The Festo Fluidic Muscle works by membrane contraction: a watertight flexible hose is wrapped in non-elastic fibres laid in a rhomboidal pattern, and pressure shortens it axially — [Power & Motion](https://www.powermotiontech.com/technologies/other-technologies/article/21883973/it-looks-like-a-piece-of-hose-but-its-a-pneumatic-tensile-actuator); [Festo MAS doc](https://ftp.festo.com/Public/PNEUMATIC/SOFTWARE_SERVICE/Documentation/2004/EN/MAS_0410_EN.pdf)
- The McKibben muscle came out of 1950s–60s artificial-limb research. Bridgestone commercialized it as the "Rubbertuator" (1983, Takagi and Sakaguchi): a high-molecular-weight rubber tube with a fibre braid, sold in kits of two for antagonistic pairs and used in a robot built with Hitachi — [cyberneticzoo](https://cyberneticzoo.com/bionics/1983-bridgestone-rubbertuator-takeo-takagi-and-yuji-sakaguchi-japanese/); [DTIC ADA299458](https://apps.dtic.mil/sti/pdfs/ADA299458.pdf); [Wikipedia: Pneumatic artificial muscles](https://Www.wikipedia.org/wiki/Air_muscle)

**Origami / vacuum-driven muscles (FOAM)**
- Li, Vogt, Rus and Wood, "Fluid-driven origami-inspired artificial muscles", PNAS 114(50):13132–13137 (Dec 2017). The muscle has three parts: a compressible skeleton, a flexible fluid-tight skin and a fluid medium. It reaches more than 90% contraction, about 600 kPa stress and peak power density above 2 kW/kg. It can be driven pneumatically or hydraulically — [MIT DSpace PDF](https://dspace.mit.edu/bitstream/1721.1/117016/1/13132.full.pdf); [PMC5740677](https://pmc.ncbi.nlm.nih.gov/articles/PMC5740677); [PubMed](https://www.pubmed.gov/29180416/)
- Nature Reviews Materials quotes Wood as saying the cost is "a few dollars per actuator". The ~600 kPa result came from a linear zig-zag skeleton with a nylon skin — [Nat Rev Mater](https://www.nature.com/articles/natrevmats201790)
- Earlier vacuum-actuated muscle-inspired structures reached about 65 kPa maximum stress and 45% contraction, limited by the 1 atm ceiling of negative pressure. Earlier McKibben-type muscles are limited to about 36% contraction by their cylindrical inflated geometry — [MIT DSpace PDF](https://dspace.mit.edu/bitstream/1721.1/117016/1/13132.full.pdf)
- A 2026 preprint on TPU-based "IN-FOAMs" (TPU-coated nylon skeletons, TPU film skins) reports more than 50% contraction. Vacuum drive avoids the risk of bursting — [arXiv 2603.15066](https://arxiv.org/html/2603.15066v1)

**Pouch motors and Peano-HASEL**
- Niiyama et al., "Pouch Motors", Soft Robotics (2015), introduced printable soft actuators with computational design. Each motor can be made in about 15 minutes, and a 12-pouch life-size hand was demonstrated — [MIT DSpace](https://dspace.mit.edu/handle/1721.1/107946)
- A later pouch-motor spherical joint reports specific power up to 230 W/kg, similar to human muscle — [NSF PAR](https://par.nsf.gov/servlets/purl/10119485)
- Peano-HASEL is electrostatic and hydraulically amplified, so it is not pneumatic, but it shares the pouch geometry. It reaches about 15% free strain and 65 N blocking force. A high-strain variant reached 23.6% strain but only 18 N. Kellaris et al. (EML 2019) model a ceiling above 10,000 J/kg specific energy. The HASEL patent is US 12,297,851 (high-strain Peano-HASEL) — [Kellaris EML model](https://rm.is.mpg.de/publications/kellaris19-eml-model); [MDPI Biomimetics 10(3):152](https://www.mdpi.com/2313-7673/10/3/152); [USPTO 12297851](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/12297851)

**Soft pneumatic actuators (fiber-reinforced, textile)**
- The Harvard soft robotic glove (Polygerinos, Walsh et al., RAS 2015) uses molded elastomer chambers with fibre reinforcement to produce bending, twisting and extending trajectories. It has inline pressure sensors with closed-loop pressure control, a waist-belt pack and an open palm. It provides active flexion with passive extension and distributes force along the finger — [Harvard Biodesign](https://biodesign.seas.harvard.edu/publications/soft-robotic-glove-hand-rehabilitation-and-task-specific-training); [Harvard Biodesign ICRA 2015](https://biodesign.seas.harvard.edu/publications/oft-robotic-glove-combined-assistance-and-home-rehabilitation); [Wyss](https://wyss.harvard.edu/soft-robotic-glove-puts-control-in-the-grasp-of-hand-impaired-patients)
- Harvard holds a related patent, US 10,788,058, "Multi-segment reinforced actuators and applications" (segmented soft actuators for an assistive glove) — [USPTO 10788058](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/10788058)
- Textile pneumatic actuators are very light and collapse flat when unpressurized (O'Neill et al., Soft Robotics 2021). Inflatable textile shoulder wearables include the ALS shoulder-elevation device (Proietti et al., Sci Transl Med 2023) and an industrial overhead-work shoulder robot worn like a shirt (Phipps et al., Sci Robotics 2024). Torques were measured in situ by McCann et al., IEEE T-MRB 2023 — [Harvard SEAS ALS](https://seas.harvard.edu/news/soft-robotic-wearable-restores-arm-function-people-als); [NSF PAR 10486034](https://par.nsf.gov/servlets/purl/10486034); [Harvard Biodesign pdf-286](https://biodesign.seas.harvard.edu/resource/pdf-286); [pdf-135](https://biodesign.seas.harvard.edu/resource/pdf-135)
- An infant-elbow fabric pneumatic actuator paper is another example of textile joint actuation — [arXiv 2310.17565](https://arxiv.org/pdf/2310.17565)

**3D-printability: measured performance of printed fluidic actuators**
- Torzini et al., Int J Adv Manuf Technol (2024): FFF-printed TPU bellows actuators lasted an average of 6,410 cycles at 3 bar, against 3,439 cycles at 1 bar for cast silicone. The authors identified print parameters that improve durability (full parameter list not retrieved) — [Springer 10.1007/s00170-024-14216-0](https://link.springer.com/article/10.1007/s00170-024-14216-0); [UniFi PDF](https://flore.unifi.it/bitstream/2158/1379015/1/Characterization%20of%20fatigue%20behavior%20of%203D%20printed%20pneumatic%20fluidic.pdf)
- Tawk, Alici et al., IEEE/ASME T-Mech (2019): a linear soft vacuum actuator (LSOVA) printed in one step on a low-cost open-source FDM printer, with no support and no post-processing. It reached about 27 N force, about 6.49 Hz bandwidth and about 21,500 cycles of life — [UOW eispapers1/3375](https://ro.uow.edu.au/eispapers1/3375); [UOW conference version 3392](https://ro.uow.edu.au/eispapers1/3392)
- LSOVAs need about 96% vacuum to contract. Related linear multi-mode actuators were FDM-printed in NinjaFlex (TPU) — [RSC Soft Matter 2022](https://pubs.rsc.org/en/content/articlehtml/2022/sm/d2sm00050d)
- A directly 3D-printed, pneumatically actuated multi-material robotic hand was fatigue-tested at 400 mbar, 20 inflations per minute — [arXiv 2310.16280](https://arxiv.org/pdf/2310.16280)
- A control paper uses Polymaker PolyFlex TPU 90A bellows with 1.25 mm uniform walls — [arXiv 2608.25171](https://arxiv.org/pdf/2608.25171)
- A 3D-printed pneumatic actuator optimization reports about 21% force gain. A TPU printed rotary actuator also exists — [MDPI Actuators 13(11):436](https://www.mdpi.com/2076-0825/13/11/436)
- The JoVE protocol for laser-cut, heat-laminated TPU film actuators gives a burst-pressure test method (ramp with a precision dispenser until burst, repeated 5 times) — [JoVE 60595](https://www.jove.com/t/60595/rapid-manufacturing-of-thin-soft-pneumatic-actuators-and-robots)

### Inferences
- **Fact-sheet summary (synthesized from the findings above, plus UNVERIFIED general engineering knowledge where marked):**

| Type | Actuator stress/force | Specific power (actuator only) | Speed/bandwidth | Efficiency | Compliance/backdrive | Cost | Noise | FDM-printable (H3C, TPU 85A–95A) | Best joints |
|---|---|---|---|---|---|---|---|---|---|
| Hydraulic cylinder/vane (central pump) | Highest (UNVERIFIED: 10–20 MPa industrial) | High, but HPU is heavy | High (>10 Hz) | Low system efficiency with throttling valves (UNVERIFIED) | Stiff; backdrivable only with open valves | High (servo valves) | Pump whine | Poor: FDM parts cannot reliably hold MPa oil; leaks/injection hazard | Full-body heavy-lift (Sarcos XOS) |
| EHA | High force density | Better power-to-weight than electromechanical (Lee et al.) | Good | Better than valve hydraulics | Can be backdrivable (PREHydrA passive return) | Medium–high | Motor+pump | Housing possibly printable, but seals and pump need metal/commercial parts | Knee, hip, ankle |
| Pneumatic cylinder | 0.6 MPa x area | Medium | Medium | Low (air compression) | Inherently compliant | Low | Exhaust hiss | Pistons need smooth bores; FDM bore leaks; buy cylinders | Simple on/off assists |
| McKibben/Festo PAM | 400–600 kPa, 20–30% stroke; Festo 40 mm: 6 kN | High | Medium (hose volume limited) | Low | Compliant; pull-only (antagonist pairs) | Low (DIY) to ~$100s (Festo, UNVERIFIED) | Hiss | Bladder printable in TPU (unproven at 0.5 MPa); braid is bought | Elbow, knee, ankle (tendon/lever) |
| Origami/vacuum (FOAM) | ~600 kPa (positive), ~65 kPa (vacuum) | >2 kW/kg | High contraction (>90%) | Unknown | Very compliant, fail-safe under vacuum | ~$ few | Pump noise | Skeleton printable (TPU/PLA); skin heat-sealed film | Elbow, knee, hand, back |
| TPU bellows / PneuNet / fiber-reinforced | 27 N (LSOVA); bellows up to 3 bar | Medium | Up to ~6.5 Hz (LSOVA) | Low | Very compliant | Very low | Low–medium | **Excellent**: proven one-step FDM | Hand, wrist, elbow, ankle assist |
| Textile pneumatic | Low pressure, large area | High (very light) | Medium | Low | Very compliant, folds flat | Low | Low | Not printed; heat-sealed TPU-coated fabric (sewing/iron) | Shoulder, hip, knee |
| Pouch motor | Low force, high stroke | ~230 W/kg (joint) | Fast | Low | Compliant | Very low | Low | Heat-sealed film; printable frames | Hand, small joints |

- **Printed TPU fatigue envelope:** the evidence suggests printed TPU is durable in the 1–3 bar range (thousands of cycles at 3 bar) and that vacuum operation gives the longest life (about 21,500 cycles). Daily exo use at roughly 5,000 steps per day would wear out a 3-bar printed bellows within about a day of walking, so printed actuators look suited to prototyping or low-cycle use (hand rehab, sit-to-stand) rather than gait assistance. This is a calculation from the cited cycle counts.
- Hydraulic fluid at MPa pressures in printed parts carries a risk of injection injury and burst fragments. Home builds should stay with low-pressure pneumatics (under 3 bar) or vacuum, which cannot burst.

### Gaps
- Burst pressures for FDM-printed TPU bellows (85A vs 95A) were not found in the retrieved snippets. The Torzini full text (fetch blocked) likely gives failure modes and parameters.
- Pleated PAM (Daerden & Lefeber) figures were not retrieved.
- No measured data was retrieved for printed hydraulic cylinders or vane motors, or printed valves.
- PneuNets and the Soft Robotics Toolkit (softroboticstoolkit.com) pages were not fetched. Their designs and figures are not cited here.
- Hackaday, Printables and GitHub open designs were not searched within the tool budget.
- Exact efficiency figures for pneumatic PAM systems (typically cited as low single-digit to ~20% overall, UNVERIFIED) were not sourced.

---

## Q2. Which fluidic approaches are most 3D-printable and safe for a home wearable?

### Takeaway
Vacuum-driven printed TPU actuators and low-pressure (≤3 bar) TPU bellows are the most printable and safest options. They have been shown to print in one step on low-cost FDM printers with no support, and they reach 6,400–21,500 cycles. Vacuum actuators cannot burst. Textile/TPU-film pneumatic actuators are also safe, but they are heat-sealed rather than printed.

### Cited Findings
- The FDM-printed vacuum LSOVA was printed in one step on a low-cost open-source FDM printer with no support material, and reached 27 N, 6.49 Hz and 21,500 cycles — [UOW 3375](https://ro.uow.edu.au/eispapers1/3375)
- FFF TPU bellows survived 6,410 cycles at 3 bar, outlasting cast silicone (3,439 cycles at 1 bar) — [Springer](https://link.springer.com/article/10.1007/s00170-024-14216-0)
- Vacuum-driven muscles avoid bursting risk while reaching high contraction — [arXiv 2603.15066](https://arxiv.org/html/2603.15066v1)
- Vacuum stress is limited to about 65 kPa by atmospheric pressure — [MIT DSpace PNAS PDF](https://dspace.mit.edu/bitstream/1721.1/117016/1/13132.full.pdf)
- TPU 90A (PolyFlex) bellows with 1.25 mm walls are used in recent control research — [arXiv 2608.25171](https://arxiv.org/pdf/2608.25171)
- Pouch motors can be fabricated in about 15 minutes each — [MIT DSpace](https://dspace.mit.edu/handle/1721.1/107946)

### Inferences
- With a Bambu H3C multi-material setup, a rigid PLA/PETG/PA skeleton or frame co-printed with TPU 95A pressure skins fits the FOAM architecture. TPU 85A gives more stroke but leaks more easily. Airtightness usually needs extra walls, slower printing, higher extrusion multiplier and possibly a sealant dip. That is general practice; specific parameters are a gap.
- Safety ranking for home use: vacuum > textile/film ≤1 bar > printed TPU bellows ≤3 bar > commercial PAM at 6 bar (whip and hose-burst hazard) > hydraulics. Exhaust noise from solenoid valves needs mufflers.

### Gaps
- No source compared TPU 85A vs 95A airtightness, and no printed valve designs with performance data were found.

---

## Q3. Total-system weight once pump/compressor/battery is included

### Takeaway
Actuator-only specific power is excellent: origami muscles exceed 2 kW/kg, and Roam's leg braces are about 2.5 lb (about 1.1 kg) per leg. The air supply dominates the total, though. Measured portable supplies are about 1.2 kg for a CO2 bottle (about 20–40 minutes of runtime) and 1.5 kg for a custom compressor. Hydraulic full-body suits were about 95 kg and tethered.

### Cited Findings
- The Illinois portable pneumatic AFO ran on compressed CO2. A 20 oz canister gave about 20 minutes of operation, with exhaust recycled to assist dorsiflexion — [Design World](https://www.designworldonline.com/fluid-power-university-profiles-uiuc/); [Machine Design](https://www.machinedesign.com/hydraulics/fluid-power-assists-rehabilitation-efforts)
- The patent US 9,480,618 ("Portable active pneumatically powered ankle-foot orthosis") describes a belt-worn CO2 bottle adding about 1.2 kg, giving about 40 minutes of continuous use, with a rotary actuator of up to about 10 Nm — [USPTO 9480618](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/9480618); [UIUC OTM](https://otm.illinois.edu/node/8326)
- KAIST built a 1.5 kg waist-worn compressor that reached 1,050 kPa for an untethered pneumatic AFO. Commercial pumps were judged too large and heavy — [KAIST koasas](https://koasas.kaist.ac.kr/handle/10203/278932); [PMC10589991](https://pmc.ncbi.nlm.nih.gov/articles/PMC10589991)
- An untethered soft origami ankle exo used a single 24 V miniature diaphragm pump for both suction and compression — [Hao Su lab 2020 DMD](https://haosu-robotics.github.io/img/Paper/2020DMD-Pneumatic%20Ankle.pdf)
- Roam Elevate leg units weigh about 2.5 lb per leg, with the compressor in a backpack — [GearJunkie](https://gearjunkie.com/winter/roam-elevate-ski-exoskeleton-review); [Digital Trends](https://digitaltrends.com/cool-tech/sarcos-robotics-powered-exosuit-guardian-xo)
- XOS 2 weighed about 95 kg, with a hydraulic engine supply over a tether — [The Register](https://www.theregister.co.uk/2010/09/28/xos_2/)
- Guardian XO (electric) draws about 500 W when walking with a 160 lb load — [GE Reports](https://www.ge.com/news/reports/xo-rbitant-strength-electric-exoskeletons-give-wearers-strength-forklift-gentler-touch)

### Inferences
- Rough system budget for a single-joint pneumatic knee assist: actuator and brace about 1 kg, plus compressor about 1–1.5 kg, plus Li-ion battery (UNVERIFIED, about 0.3–0.6 kg for an hour), plus valves and manifold (about 0.1–0.3 kg). That totals about 2.5–3.5 kg per leg-system, comparable to electric knee exos. The specific-power advantage of PAMs largely disappears once the supply is counted. This is inferred from the cited component weights.
- CO2 cartridges suit short demos (20–40 minutes per refill) but are costly per hour and get cold. Compressors suit daily use.
- Pneumatic round-trip efficiency is poor (compression heat loss and exhaust). Energy per step is therefore higher than an electric drive, so the battery has to be oversized. The general principle is UNVERIFIED, with no quantitative source retrieved.

### Gaps
- No full-system weight for Roam Ascend or Elevate (backpack, compressor, battery) was found in official sources.
- No direct head-to-head comparison of pneumatic vs electric total-system mass was retrieved.

---

## Q4. What do Roam Robotics and similar commercial pneumatic exos do?

### Takeaway
Roam uses inflatable fabric/bellows actuators at the knee, driven by a backpack or hip compressor, with a carbon-fibre brace and AI-informed control. Products are Elevate (ski) and Ascend (knee OA, registered FDA Class I), and military variants. Harvard/ReWalk's ReStore is a soft exosuit that is cable-driven rather than pneumatic. Harvard's pneumatic textile wearables (glove, shoulder) remain research or clinical prototypes.

### Cited Findings
- Roam's Ascend is a pneumatic, AI-informed knee orthosis. The company says air gives a better power-to-weight ratio, and reports an average 46% pain reduction and 67% functional improvement in a knee-OA study — [Robotics 24/7](https://www.robotics247.com/article/roam_robotics_relies_air_flexible_affordable_wearable_robots)
- Ascend is registered as an FDA Class I device for knee osteoarthritis and instability. That is registration, not a 510(k) clearance. It uses a power source and air compressor, and a carbon-fibre design — [PR Newswire launch](https://www.prnewswire.com/news-releases/roam-robotics-announces-ascend-smart-knee-pioneering-a-new-era-of-human-mobility-301279054.html); [Robotics & Automation News](https://roboticsandautomationnews.com/2021/05/07/roam-robotics-launches-smart-knee-a-robotic-partial-exoskeleton/43111)
- Roam has a partnership with the SF VA Health Care System to study veterans — [PR Newswire](https://prnewswire.com/news-releases/roam-robotics-launches-partnership-with-the-san-francisco-va-health-care-system-to-study-the-impact-of-its-robotic-wearable-on-the-veteran-population-301439548.html)
- Elevate (ski): an actuator straightens the brace when inflated, fed by a backpack compressor. It offloads up to 30% of body weight. Founder: Tim Swift — [GearJunkie](https://gearjunkie.com/roam-elevate-ski-exoskeleton-review); [Outside](https://www.outsideonline.com/outdoor-adventure/snow-sports/roam-robotics-elevate-exoskeleton-skiing-future/?scope=anon); [TechCrunch](https://techcrunch.com/?p=1614588); [The Robot Report](https://www.therobotreport.com/roam-robotics-12m-skiing-exoskeleton/)
- Harvard licensed its lower-extremity soft exosuit to ReWalk (2016, with more IP in 2019). The resulting ReStore received a CE mark and FDA clearance for rehab clinics. Development was funded by DARPA Warrior Web — [Wyss/ReWalk](https://wyss.harvard.edu/wyss-institute-collaborates-with-rewalk-robotics-to-develop-wearable-exosuits-for-patients-with-limited-mobility); [Harvard OTD](https://otd.harvard.edu/news/collaboration-with-rewalk-robotics-to-develop-wearable-exosuits-for-patient); [Wyss soft exosuit](https://wyss.harvard.edu/technology/soft-exosuit)

### Inferences
- Roam's architecture can serve as a template for a DIY build: a single inflatable bellows anterior to the knee acting on a lever, low-pressure fabric (TPU-coated nylon), a small compressor with tank and valves, and IMU-based gait-phase control. Roam's patent text (CA 3179848) notes variants without valves, which suggests direct pump-to-actuator drive.

### Gaps
- Roam's actuator pressure, torque, total weight and battery life were not found. Company status in 2026 (funding, products) was not verified.

---

## Q5. Key patents, assignees and expiry

### Takeaway
The core McKibben, Bridgestone and Festo muscle patents date from the 1980s–2000s and have expired. Roam's pneumatic exo patents (granted 2025) are live into the 2040s. The Harvard soft-glove and soft-actuator patents and the HASEL patents are live. US utility patents generally run 20 years from the earliest non-provisional filing date, subject to term adjustment (general rule, UNVERIFIED per patent).

### Cited Findings
- **US 12,251,826 B2** (granted 18 Mar 2025), "Pneumatic exomuscle system and method": inflatable actuators plus pneumatic and control modules. Inventors include Tim Swift (Roam) — [USPTO Gazette](https://patentsgazette.uspto.gov/week11/OG/html/1532-3/US12251826-20250318.html); [Google Patents](https://patents.google.com/patent/US12251826)
- **US 12,324,780 B2** (granted 10 Jun 2025): an exoskeleton with a bellows actuator, a knee-area coupling branch and pneumatic lines (Roam family) — [USPTO Gazette](https://patentsgazette.uspto.gov/week23/OG/html/1535-2/US12324780-20250610.html)
- **US 12,454,047 B2** (granted 28 Oct 2025): an exoskeleton with upper and lower arms coupled above and below the knee (Roam family) — [USPTO Gazette](https://patentsgazette.uspto.gov/week43/OG/html/1539-4/US12454047-20251028.html)
- **CA 3179848** (from WO 2021/242742): pneumatic power transmission and bellows actuators, with some claims having no valves. **CA 3179856**: fit and suspension for a mobile robot — [CIPO 3179848](https://brevets-patents.ic.gc.ca/opic-cipo/cpd/eng/patent/3179848/summary.html); [CIPO 3179856](https://brevets-patents.ic.gc.ca/opic-cipo/cpd/eng/patent/3179856/summary.html)
- Roam's US 2021/0369539 A1 application — [PDF](https://patentimages.storage.googleapis.com/fd/9b/ce/9d9c69f00c10f2/US20210369539A1.pdf); ES 3052257 T3, "Exoskeleton with user interface and feedback system" — [Google Patents](https://patents.google.com/patent/ES3052257T3/es)
- **US 6,349,746** (Feb 2002, Bergemann et al.) is cited by later patents, together with **US 4,615,260**, as designs that led to commercial pneumatic-muscle products. The search did not confirm the assignee — [uspto.report 6868773](https://uspto.report/patent/grant/6868773); [USPTO 9486883](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/9486883)
- **US 10,788,058** (Harvard), "Multi-segment reinforced actuators and applications", covers glove use — [USPTO](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/10788058)
- **US 9,480,618**, "Portable active pneumatically powered ankle-foot orthosis" (U. Illinois) — [USPTO](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/9480618)
- **US 12,297,851**, "High strain Peano hydraulically amplified self-healing electrostatic (HASEL) transducers" (CU Boulder / Artimus lineage) — [USPTO](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/12297851)
- **US 8,307,753 / US 9,486,883**, "Fluidic artificial muscle actuator and swaging process therefor" — [USPTO 8307753](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/8307753)

### Inferences
- Expiry estimates (20 years from filing; UNVERIFIED without the filing dates):
  - US 4,615,260 (filed ~1984; believed Bridgestone "pulling actuator", UNVERIFIED): expired by ~2004.
  - US 6,349,746 (filed ~1999–2000; widely associated with Festo's Fluidic Muscle, assignee UNVERIFIED): expired ~2019–2020.
  - Festo DMSP/MAS muscle core: off-patent. DIY McKibben/braided muscles are free to build.
  - Roam US 12,251,826, 12,324,780 and 12,454,047 (priority ~2019–2021): live until ~2039–2041.
  - The Harvard soft-glove family (priority ~2013–2015): live until ~2033–2035. The task mentioned US 10,028,878 for the glove, but searches did not confirm that number.
  - Origami/FOAM (Li, Vogt, Rus, Wood; priority ~2017): any patents would be live until ~2037. No patent number was found.
  - Sarcos (XOS/Guardian): no specific patent numbers were retrieved.
- For personal non-commercial use, building copies has limited practical exposure. Formally, US law has no general personal-use exemption, so this is a legal nuance to note.

### Gaps
- Filing dates, legal status and assignees could not be confirmed, because the Google Patents fetch was blocked. Unconfirmed items: Festo assignee of US 6,349,746, the Bridgestone Rubbertuator patents, Sarcos XOS/Guardian patents, Harvard glove patent numbers (US 10,028,878 unconfirmed) and any Vogt/Li origami-muscle patent (MIT/Harvard).
- Status of the Roam continuation applications in 2026 is unknown.
