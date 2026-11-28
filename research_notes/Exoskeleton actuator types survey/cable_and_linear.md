# Cable-Based and Linear Electric Actuators for Exoskeleton / Powered-Suit Joints

Research note scope: capstan drives, Bowden-cable remote actuation, twisted string actuators (TSA), pulley/tendon drives, ball/lead/planetary-roller screws, linear motors/voice coils, and linear actuators driving joints through linkages. Date of research: 2026-11-28.

Method caveat: WebFetch could not reach several hosts from this session (hackaday.com and arxiv.org failed DNS resolution because they are outside the session's allowed network domains). All findings below come from search-result snippets of primary or near-primary sources (papers, patent records, FDA/NICE pages). Items marked **[unverified: background knowledge]** in the Inferences sections are engineering rules of thumb from general knowledge that I could not tie to a fetched source this session. The report writer should treat them as context, not as cited facts.

---

## Q1. Which cable/linear approaches are lightest on the body and most printable?

### Takeaway
Bowden-cable remote actuation (the Harvard/ReWalk soft-exosuit style) puts the least mass at the joint. The motor sits at the waist or back, so the distal hardware is only fabric, anchors and a cable end. The cost is friction loss that grows with total bend angle. The most printable options are capstan drives and TSAs, where almost all structure is FDM-printable and only the motor, bearings and rope/cable must be bought. Screw drives (ball, lead, roller) are the least printable because the screw and nut must be bought, though their housings, linkages and cuffs print well.

### Cited Findings

**Bowden-cable remote actuation (soft exosuits)**
- Working principle: motors in a waist-mounted pack pull an inner cable inside an outer sheath. In ReWalk ReStore, two Bowden cables run to the calf wrap and the insole and give plantarflexion and dorsiflexion assistance to the paretic ankle — [NICE MIB239](https://www.nice.org.uk/advice/mib239/chapter/The-technology); [FDA K190337 summary](https://fda.innolitics.com/device/K190337)
- ReStore plantarflexion force is set by the therapist from 0–25% of patient body weight. Dorsiflexion uses 0–5 cm of cable travel. Load cells on the cables give force feedback and IMUs on both feet detect gait events — [FDA 510(k) K190337](https://510k.innolitics.com/device/K190337); [ReStore clinician packet](https://golifeward.com/wp-content/uploads/2021/03/ReStore-Exo-Suit_Info-Packet-for-Clinicians-v2.pdf)
- ReStore system mass is about 5 kg (11 lb), or "<5 kg" in the clinician packet. Sources differ slightly and I found no official datasheet — [medicaldevice-network](https://www.medicaldevice-network.com/projects/restore-exo-suit/); [ReStore clinician packet](https://golifeward.com/wp-content/uploads/2021/03/ReStore-Exo-Suit_Info-Packet-for-Clinicians-v2.pdf)
- ReStore received FDA clearance on 2019-06-03 (K190337) for stroke hemiparesis gait rehab under therapist supervision. It also has a CE mark — [FDA K190337](https://fda.innolitics.com/device/K190337); [The Robot Report](https://www.therobotreport.com/rewalk-robotics-wins-ce-mark-for-restore-soft-exoskeleton/). ReWalk now trades as Lifeward ([golifeward.com](https://golifeward.com/blog/restore-exo-suit-robotic-system/))
- Harvard portable hip exosuit (Kim et al., Science 2019): Bowden cables carry force from a back-mounted actuation unit, and the battery sits on the abdomen. Desired peak assist force was 300 N. Metabolic cost fell 9.3% for walking at 1.5 m/s and 4.0% for running at 2.5 m/s — [Kim et al. 2019 supplement](https://jychennk.github.io/papers/Kim%20et%20al_2019_sm.pdf); [Harvard Biodesign PDF](https://biodesign.seas.harvard.edu/resource/pdf-299); [SEAS news](https://www.seas.harvard.edu/news/2019/08/suit-up-with-robot-to-walk-and-run-more-easily)
- Efficiency model: Fin/Fout = e^(−μθ), where θ is the total sheath wrap angle. Transmission depends on total bend angle, pretension and sheath–tendon friction — [Hofmann, ETH, Bowden remote actuation](https://www.research-collection.ethz.ch/bitstream/20.500.11850/257080/1/Hofmann_Design%20and%20Evaluation%20of%20a%20Bowden%20Cable%20Based%20Remote%20Actuation%20System%20for%20Wearabl.pdf); [Frontiers Robot. AI 2018](https://www.frontiersin.org/journals/robotics-and-ai/articles/10.3389/frobt.2018.00105/pdf)
- Measured efficiency: one on-body flexible-exoskeleton study found efficiency depended strongly on cable length rather than velocity. The best value was 78.68% at a 475 mm cable length. Friction between wire and sheath was identified as the main weakness — [Applied Bionics & Biomech. 2022 (PMC9352506)](https://pmc.ncbi.nlm.nih.gov/articles/PMC9352506)
- An SRI patent states that Bowden efficiency can fall to about 25% at large bend angles. This is a patent claim, not an independent measurement — [US10443646 / US10655670](https://patents.google.com/patent/US10443646)
- Bidirectional Bowden transmissions must be preloaded to prevent backlash, which adds friction and stiction nonlinearity — [Kim (Collins lab) 2017 T-RO](https://scholar.harvard.edu/sites/scholar.harvard.edu/files/myunghee_kim/files/kim_2017_tro_2dof_endeffector_accepted.pdf)
- Collins-lab tethered emulators use an off-board benchtop motor and a Bowden cable, which also acts as series elasticity. The prosthesis emulator reached 175 Nm peak and 1.0 kW peak power. An ankle exo end-effector reached 180 Nm plantarflexion on the bench. Tether interference was under 1 Nm — [Caputo & Collins 2014 JBME](https://www.andrew.cmu.edu/user/shc17/Prosthesis_Testbed/Caputo_2014_JBME.pdf); [Witte 2015 ICRA](https://www.andrew.cmu.edu/user/shc17/Witte_2015_ICRA---submitted.pdf); [Collins 2015 ICRA](https://www.andrew.cmu.edu/user/shc17/Collins_2015_ICRA---submitted.pdf)

**Tendon/pulley drives (non-Bowden, e.g. Myosuit)**
- ETH/MyoSwiss Myosuit: a tendon-driven bi-articular "anti-gravity" exosuit for knee and hip. It weighs 4.1 kg (4.6 kg with batteries), which the authors call one of the lightest untethered devices able to give gravity support at knee and hip. They compare it with other exosuit-type devices at 13–48 kg — [Schmidt et al., Front. Neurorobot. 2017](https://www.frontiersin.org/articles/10.3389/fnbot.2017.00057/full)
- A 2025 two-DOF tendon driver unit for cable-driven wearables reports 1.5 Nm rated and 3 Nm peak torque at the spool. This is a different device from the Myosuit — [arXiv 2504.17736](https://arxiv.org/html/2504.17736v1)
- A cable-driven knee exoskeleton weighs 1.7 kg (excluding 292 g of batteries) and has 0.4 Nm unpowered backdrive torque — [NSF PAR 10388765 / search snippet](https://par.nsf.gov/servlets/purl/10388765)

**Capstan drives**
- Capstans offer low inertia and zero backlash, but their low torque density often needs extra reduction stages. A rope-drive system was used on a 90 kg biped — [Sandia/OSTI 1340266](https://www.osti.gov/pages/servlets/purl/1340266)
- Forte low-cost arm (2025): steel-cable capstans at shoulder and elbow, conventional gears elsewhere. The authors judged that capstans at every joint would add weight and complexity without a clear gain — [arXiv 2507.15693](https://arxiv.org/html/2507.15693v1)
- DIY printed capstan: a PLA capstan test stand with an 8.55:1 reduction weighs 852 g — [GitHub ZARO1/capstan-drive](https://github.com/ZARO1/capstan-drive); see also [GitHub jshet/Capstan-Drive](https://github.com/jshet/Capstan-Drive)
- Aaed Musa (CARA robot dog): 12 joints, each a 3D-printed capstan with an Eaglepower 90 KV BLDC motor. Rope evolved from shoelaces to steel cable, which fatigued and snapped within hours, to Dyneema DM-20. Files are sold via Patreon. A 4:1 belt stage plus an 8:1 capstan gives 32:1 overall — [Hackster](https://www.hackster.io/news/aaed-musa-s-capstan-drive-equipped-robot-dog-amazes-us-9ae9cea22714); [Hackaday 2024](https://hackaday.com/2024/06/03/gears-are-old-and-busted-capstans-are-cool)
- Musa's rope-versus-steel demonstration made an oversized steel cable fail in about 14,400 cycles (3600×4) — [RSSC list](https://groups.google.com/g/rssc-list/c/p6uRPyKvTEk)
- A 3D-printed rope actuator (Hackaday, January 2026) produced about 9 N·m at 5 A, but its printed pulleys broke at higher torque. Commenters raised creep and heat softening of printed plastic (opinion only) — [Hackaday 2026-01-05](https://hackaday.com/2026/01/05/tying-up-loose-ends-on-a-rope-based-robot-actuator) (snippet only; page not fetchable)
- Further capstan sources: [Aaron Newman, "Capstan drives: affordable precision"](https://aaronnewmanb.substack.com/p/capstan-drives-affordable-precision); [Ridgway MASc thesis 2023, U. Toronto](https://www.dynsyslab.org/wp-content/papercite-data/theses/MASc-Ridgway-2023.pdf); [Volbeda MSc, U. Twente](https://essay.utwente.nl/fileshare/file/103595/103595_Volbeda_MA_EEMCS.pdf)

**Twisted string actuators**
- Principle: a motor twists two or more strings, which shortens them. This works like a lightweight, compliant, high-ratio linear "gear" — [Popov/Gaponov/Ryu, KAIST/Northwestern workshop paper](https://www.eecs.northwestern.edu/~argall/14rar/submissions/popov.pdf)
- Elbow exoskeletons with TSAs: a 1-DOF design is reported as light, compact and high in payload-to-weight ratio — [KAIST IRIS](https://iris.kaist.ac.kr/publication/twisted-strings-based-elbow-exoskeleton/). A bidirectional antagonistic TSA elbow also exists — [KAIST IRIS](https://iris.kaist.ac.kr/publication/bidirectional-elbow-exoskeleton-based-on-twisted-string-actuators/). An sEMG-driven TSA soft elbow exosuit appears in Hosseini et al., IEEE RA-L 2020 — [EPFL Infoscience](https://infoscience.epfl.ch/record/277162); [UniBo post-print](https://cris.unibo.it/bitstream/11585/760248/3/soft%20exosuit%20based%20post%20print.pdf)
- A portable TSA elbow exo (2022) proposed a 0.033 m optimal string length and a 1.5–3 Nm torque range. These are preliminary computational figures — [arXiv 2202.03147](https://arxiv.org/pdf/2202.03147)
- An EMG-controlled TSA elbow exo tracked flexion and extension with added loads up to 1.5 kg, with more velocity oscillation as load rose — [Curr. Dir. Biomed. Eng. 2022](https://doaj.org/article/1b231af6ab534256965b5b1257243dbd)
- A TSA ankle exoskeleton for running assistance exists — [PMC12304788](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC12304788/)

**Screw drives and linkages**
- A ball-screw SEA for a knee exoskeleton uses a BLDC motor, a 3:1 gear stage, a 2 mm-lead ball screw and a die spring. The ball screw was chosen for high ratio, efficiency and backdrivability — [Cambridge Wearable Technologies 2023, SEA knee exo](https://www.cambridge.org/core/product/FBEBF3966808F9AC51138792D3B6BF10/core-reader)
- A bio-inspired ball-screw knee exoskeleton weighs 14.7 kg with the actuation unit on the back. Its authors say the ball screw limits transparency and compliance — [PMC9677347 / Frontiers Hum. Neurosci. 2022](https://pmc.ncbi.nlm.nih.gov/articles/PMC9677347)
- For contrast, a belt-drive knee-ankle orthosis gives 30 Nm continuous and 60 Nm peak per joint, with each actuator under 1.2 kg — [Zhu & Gregg, TMECH 2021](https://locolab.robotics.umich.edu/documents/ZhuGregg-TMECH2021.pdf)
- Open-source context: OpenExo (NAU, Science Robotics 2025) is an open-source modular exoskeleton covering several joints. Snippets did not show it using screw actuators — [theopenexo.nau.edu](https://theopenexo.nau.edu/). OpenSEA is a 3D-printed planetary-gear SEA for the elbow, not a screw — [Frontiers Robot. AI 2025](https://www.frontiersin.org/articles/10.3389/frobt.2025.1528266/full). Printed lead-screw linear axes driven by NEMA8 steppers appear in [MIT CBA](https://tourlomousis.pages.cba.mit.edu/3dp-mini-linear-axes) and [Element14](https://community.element14.com/challenges-projects/design-challenges/start-a-movement-challenge/a/projects/PR58/linear-actuator)

### Inferences
- **Lightest at the joint:** Bowden exosuits (ReStore at about 5 kg total, Harvard hip suit at 300 N peak) and tendon exosuits (Myosuit at 4.1 kg) win clearly over rigid ball-screw devices (14.7 kg). They move the motor proximally and use the body as the frame.
- **Most printable:** capstan drums and frames, TSA housings, spools, cuffs and Bowden anchor/termination blocks all print well. The bought parts are:
  - Dyneema/UHMWPE braid (e.g. DM-20) or 7×19 steel cable
  - Bowden sheath (bicycle brake housing, or PTFE-lined housing)
  - Bearings (608/6800-series)
  - BLDC or gimbal motor and driver
  - Load cell
  - Screws, nuts and shafts
- **Printed-capstan failure modes:** documented failures are printed pulleys cracking near about 9 N·m and creep/heat concerns. This suggests:
  - PA-CF or PETG/ASA for drums
  - Metal pins or a metal hub at the cable anchor
  - Larger drum diameter, keeping steel-cable bend ratios near 20× wire diameter **[unverified: background knowledge]**
  - Dyneema rather than steel for fatigue life, based on Musa's experience
- **Fit by joint:**
  - Hip and ankle: Bowden or tendon exosuits; ankle plantarflexion is the most proven
  - Knee: ball screw plus linkage or a capstan for high torque; tendon (Myosuit) for gravity support
  - Elbow: TSA (1.5–3 Nm class prototypes)
  - Shoulder: capstan or cable rigid designs
  - Back: tendon/cable "exo-tendon" designs **[unverified: background knowledge]**
- **Voice coils and linear motors:** I found no exoskeleton-joint source this session. **[Unverified: background knowledge]** Voice coils and linear motors have very low force density (roughly tens of N per kg continuous). They are mainly used in haptics and benchtop emulators, not wearable joints.

### Gaps
- I could not fetch the Hackaday 2026 rope-actuator page or the arXiv Forte paper (blocked hosts), so their full specs are missing: cable diameter, backlash, repeatability, cost.
- I found no published measured torque density (Nm/kg) for a 3D-printed capstan in an exoskeleton.
- I found no source on linear motors or voice coils in wearable exoskeleton joints.
- I found no Harvard hip-exosuit actuator mass figure; the 2019 supplement excerpt was truncated.

---

## Q2. How do capstan drives and TSAs compare to gears in torque density, backlash and printability?

### Takeaway
Capstans give zero-backlash, highly backdrivable single-stage reductions of about 8–10:1 that are easy to print, because rope friction rather than tooth precision carries the load. Per stage they are bulky (low torque density), so builders often add a belt stage. TSAs give very high, variable reduction in a tiny, light package, but they are nonlinear, one-directional (pull-only), and have limited stroke and string life. Gears are more compact for a given ratio but backlash grows with print tolerance.

### Cited Findings
- Capstans: zero backlash and low inertia, but low torque density, often needing extra reduction stages — [Sandia/OSTI](https://www.osti.gov/pages/servlets/purl/1340266)
- Typical printed capstan ratios: 8:1 (Forte arm, Musa) and 8.55:1 (ZARO1 PLA stand, 852 g). Ratios of 32:1 are reached by combining a 4:1 belt with an 8:1 capstan — [arXiv 2507.15693](https://arxiv.org/pdf/2507.15693); [GitHub ZARO1](https://github.com/ZARO1/capstan-drive); [Hackster](https://www.hackster.io/news/aaed-musa-s-capstan-drive-equipped-robot-dog-amazes-us-9ae9cea22714)
- Forte authors chose gears over capstans for the distal joints because capstans everywhere add weight and complexity without performance gain — [arXiv 2507.15693](https://arxiv.org/html/2507.15693v1)
- TSA advantages: light, compliant, efficient, with a "string-as-gear" transmission — [Popov et al.](https://www.eecs.northwestern.edu/~argall/14rar/submissions/popov.pdf)
- Cable drives can reach up to about 96% efficiency when properly implemented. Large-angle Bowden routing falls to 25–79% — [Hofmann ETH](https://www.research-collection.ethz.ch/bitstream/20.500.11850/257080/1/Hofmann_Design%20and%20Evaluation%20of%20a%20Bowden%20Cable%20Based%20Remote%20Actuation%20System%20for%20Wearabl.pdf); [PMC9352506](https://pmc.ncbi.nlm.nih.gov/articles/PMC9352506)
- Gear comparison: high-ratio planetary gearboxes have low efficiency and poor backdrivability. Single-stage planetaries are efficient and low-impedance. A single-stage planetary knee-ankle prosthesis backdrives at about 3 Nm — [NSF PAR 10171851](https://par.nsf.gov/servlets/purl/10171851); [NSF PAR 10496130](https://par.nsf.gov/servlets/purl/10496130)

### Inferences
| Property | Capstan (printed) | TSA | Printed spur/planetary/cycloidal | Ball/lead screw + linkage |
|---|---|---|---|---|
| Ratio per stage | about 5–12:1 (8–8.55:1 documented) | Effectively very high, varies with twist angle | 3–10:1 per planetary stage; 10–50:1 cycloidal | Set by lead and lever arm; high |
| Backlash | ~0 (cited) | ~0 under tension, but pull-only | Grows with FDM tolerance **[unverified]** | Ball screw low; lead screw moderate **[unverified]** |
| Backdrivability | High (cited "low inertia") | Low to moderate; nonlinear **[unverified]** | Good single-stage, poor multi-stage (cited) | Ball screw backdrivable (cited); lead screw often self-locking **[unverified]** |
| Torque density | Low per stage (cited) | High force per mass at actuator **[unverified]** | Higher than capstan for the same envelope | High force; heavy rigid frame (14.7 kg example) |
| Printability | Excellent; buy rope, bearings, motor | Excellent; buy string (Dyneema), motor, bearings | Good, but wear and backlash in PLA | Housing only; buy screw and nut |
| Failure mode | Printed pulley cracking about 9 N·m (cited); cable fatigue | String wear and fatigue | Tooth wear and creep | Buckling; nut wear |

- **[Unverified: background knowledge]** TSA stroke is typically limited to about 20–30% of untwisted string length before efficiency and life collapse. TSA transmission ratio rises sharply as the string contracts.

### Gaps
- I found no head-to-head published benchmark (Nm/kg, backlash in arcmin) of a printed capstan versus a printed planetary or cycloidal gear.
- I could not retrieve TSA efficiency and lifetime numbers. The Gaponov/Popov/Ryu 2014 IEEE/ASME TMECH modelling paper is the likely primary source but was not reachable.

---

## Q3. Which commercial exoskeletons/exosuits use these, and with what specs?

### Takeaway
The flagship commercial cable exosuit is ReWalk/Lifeward ReStore, which uses Harvard-licensed Bowden-cable ankle assist and is FDA-cleared. MyoSwiss Myosuit is a commercial tendon-driven knee/hip suit. Ekso Bionics holds a ball-screw-plus-tensile-member joint actuator patent. Most research-grade Bowden systems come from the Walsh (Harvard) and Collins (CMU, later Stanford) labs.

### Cited Findings
- **ReWalk/Lifeward ReStore**:
  - Bowden-cable ankle plantarflexion and dorsiflexion assist from a waist pack
  - Plantarflexion force set at 0–25% of body weight; dorsiflexion uses 0–5 cm cable travel
  - Load-cell force feedback and IMUs on both feet
  - About 5 kg system mass
  - FDA K190337 (2019-06-03) and CE mark
  - Licensed from Harvard/Wyss — [FDA K190337](https://fda.innolitics.com/device/K190337); [NICE MIB239](https://www.nice.org.uk/advice/mib239/chapter/The-technology); [Wyss soft exosuit](https://wyss.harvard.edu/technology/soft-exosuit)
- **MyoSwiss Myosuit** (spin-off of ETH Zurich): tendon-driven bi-articular suit for knee and hip, 4.1 kg (4.6 kg with batteries) — [Front. Neurorobot. 2017](https://www.frontiersin.org/articles/10.3389/fnbot.2017.00057/full)
- **Harvard portable hip exosuit** (research): Bowden cables from a back-mounted actuator, 300 N peak assist, 9.3% (walking) and 4.0% (running) metabolic reduction — [Kim et al. 2019 SM](https://jychennk.github.io/papers/Kim%20et%20al_2019_sm.pdf)
- **Collins-lab emulators** (research): off-board motor plus Bowden cable; 175–180 Nm peak and about 1 kW peak power — [Caputo 2014](https://www.andrew.cmu.edu/user/shc17/Prosthesis_Testbed/Caputo_2014_JBME.pdf)
- **SRI International (Superflex / Seismic lineage)**: patent families on TSA-actuated exosuits and "efficient Bowden cable systems" — [US9950422](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/9950422); [US10443646](https://patents.google.com/patent/US10443646)
- **Ekso Bionics**: ball-screw plus tensile-member exoskeleton joint actuator patent (see Q4) — [Justia 10702441](https://patents.justia.com/patent/10702441)

### Inferences
- **[Unverified: background knowledge]** Samsung GEMS / Bot Fit hip assist uses compact geared rotary actuators, not cables or screws, so it is likely outside this survey's actuator class. The Seismic powered clothing (SRI spin-off) used cable and "electric muscle" actuators but ceased consumer operations around 2021–2022.
- **[Unverified: background knowledge]** In commercial rigid exoskeletons, ball-screw-through-linkage knee/hip actuators are common in older designs (e.g. Ekso, some ReWalk Personal generations). I did not verify specific specs this session.

### Gaps
- I found no official ReStore datasheet (peak force in N, cable stroke for plantarflexion, battery life) and no Myosuit motor torque or cable force spec.
- I found no verified data on commercial products using TSAs, capstans or planetary roller screws in wearables.

---

## Q4. Key patents and expiry?

### Takeaway
The core Harvard soft-exosuit patent, US 9,351,900 (filed 2013, granted 2016), and its continuation US 10,427,293 run to about 2033 nominally. SRI holds the main US TSA-exosuit and Bowden-efficiency families (filed about 2014–2016, nominal expiry about 2034–2036). Redwood Robotics' TSA transmission US 9,574,646 and Ekso's ball-screw-tensile actuator US 10,702,441 (filed 2017, nominal expiry about 2037) are also live. For personal-use DIY this mostly matters as prior-art reading. Maintenance-fee status was not verifiable here.

### Cited Findings
| Patent | Title | Assignee | Dates | Status (as found) | Source |
|---|---|---|---|---|---|
| US 9,351,900 B2 | Soft exosuit for assistance with human motion | President & Fellows of Harvard College | Filed 2013-09-17; granted 2016-05-31 | Assigned to Harvard; licensed to ReWalk | [9235.net record](https://9235.net/patent/US9351900B2.html?ds=us&p=17); [Wyss patent digest 2016](https://wyss.harvard.edu/patent-digest-spring-2016) |
| US 10,427,293 | Continuation of the above | Harvard | Granted 2019-10-01 | — | [Wyss/search snippet](https://wyss.harvard.edu/news/patent-digest-spring-2016) |
| EP 3194769 | Soft exosuit (EP counterpart family) | Harvard | — | — | [EPO](https://data.epo.org/publication-server/rest/v1.2/patents/EP3194769NWA2/document.html) |
| US 9,272,425 B2 | Twisted string actuator systems | SRI International (inventors incl. Garcia, Kornbluh) | — | Google lists "active" | [Google Patents](https://patents.google.com/patent/US9272425) |
| US 9,950,422 | Twisted string actuators for an exosuit system | Likely SRI (inventors McCoy, Mahoney, Kernbaum, Kornbluh et al.; assignee not shown in snippet) | — | — | [USPTO PDF](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/9950422) |
| US 9,266,233 / 9,403,272 / 9,427,864 | Exosuit system | SRI International | — | — | [uspto.report](https://uspto.report/patent/grant/9266233); [Justia](https://patents.justia.com/patent/9403272) |
| US 9,574,646 | Twisted string transmission | Redwood Robotics Inc. (Edsinger, Magnusson) | Granted 2017-02-21 | — | [uspto.report](https://uspto.report/patent/grant/9574646) |
| US 11,946,533 | Twisted string actuator | Not confirmed | — | — | [USPTO PDF](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/11946533) |
| US 12,571,457 | Actuator, and robot, brace, and haptic device including the same (TSA-related) | Not confirmed; JP priority 2023-11-27 | — | — | [USPTO PDF](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/12571457) |
| US 10,443,646 B2 / US 10,655,670 | Efficient Bowden cable system | SRI International (Kernbaum, Kornbluh) | Priority 2015-05-11; PCT 2016-05-11; EP 3295046 B1 granted 2021-03-31 | Google lists "active" | [Google Patents](https://patents.google.com/patent/US10443646); [EPO](https://data.epo.org/gpi/EP3295046B1) |
| US 10,702,441 B2 | Ball screw and tensile member exoskeleton joint actuation device | Ekso Bionics, Inc. (Julin, Hughes) | Provisional 2016-05-04; filed 2017-04-27; granted 2020-07-07 | — | [Google Patents](https://patents.google.com/patent/US10702441); [Justia](https://patents.justia.com/patent/10702441) |
| US 11,673,253 | Actuator devices for human exoskeleton joints | Not confirmed | — | — | [Google Patents](https://patents.google.com/patent/US11673253) |
| US 12,127,995 | Ankle exoskeleton device and control system | Not confirmed (Collins-lab related per search) | — | — | [USPTO PDF](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/12127995) |
| US 10,555,865 | Torque control methods for an exoskeleton device | Not confirmed (Collins-lab related per search) | — | — | [USPTO PDF](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/10555865) |

### Inferences
- Nominal US expiry is 20 years from the earliest non-provisional filing, plus any patent term adjustment, provided maintenance fees are paid:
  - US 9,351,900: about 2033
  - SRI Bowden family: about 2036
  - Ekso US 10,702,441: about 2037
- Basic capstan drives, Bowden cables, ball/lead/roller screws and twisted-string transmission in general are old art. **[Unverified: background knowledge]** Basic planetary roller screws date to the 1940s–50s (Strandgren). Modern patents only cover specific integrations.
- For personal, non-commercial DIY use, these patents mainly serve as design references. Practical patent risk applies only if the work is commercialized.

### Gaps
- Legal status (maintenance fees paid or lapsed, PTA) was not verifiable for any patent; Google Patents pages could not be fetched.
- I did not identify specific planetary roller screw patents (SKF, Rollvis, Exlar) or Samsung GEMS cable patents this session.
- I did not retrieve the full Harvard exosuit family list (WO2014/109799, WO2016/044251 etc.) or Bowden-specific claim language.
