# Artificial Muscles and Smart-Material Actuators for Wearable Exoskeletons (survey notes, as of Nov 2026)

Method note: these notes come from about 18 web searches. Every attempt to fetch a full page (PMC, DTIC/HDIAC, Google Patents) failed because those hosts are blocked in this session's network. Figures below therefore come from search-result abstracts and snippets of primary sources (Nature, Science Robotics, arXiv, USPTO, university news), not from full texts. Anything labelled "background knowledge (unverified here)" is the researcher's prior knowledge that could not be re-checked against a source in this session. The report writer should treat those items as lower confidence.

Human skeletal muscle reference (from the task brief): about 50–284 W/kg, about 0.35 MPa sustained stress, about 20% strain. Strain is also given as ~20% in the [UT Dallas TCP coverage](https://spectrum.ieee.org/fishing-line-makes-superhuman-artificial-muscles).

---

## Q1. Which artificial muscles can realistically power an exoskeleton joint today, and at what scale (hand/finger vs knee/hip)?

### Takeaway
As of late 2026, no artificial muscle has been shown powering a knee or hip exoskeleton that delivers useful, human-scale assist torque (roughly tens of N·m) in a wearable, peer-reviewed demonstration. What actually works today is hand, finger and wrist devices driven by SMA or TCP. These deliver torques around 1 N·m, take seconds to cycle, and run at about 1–5% efficiency. HASEL/Peano-HASEL electrohydraulics are the best candidate for larger joints: about 50–160 W/kg, DC to 100+ Hz, and roughly 1% of a motor's energy while holding. So far they have powered robotic legs at about 5 Hz, not human-worn exos, and they need 6–10 kV. Electric motors and pneumatics remain the practical choice for knee and hip.

### Cited Findings

**HASEL / Peano-HASEL electrohydraulic (Keplinger lab at CU Boulder, then MPI-IS; Artimus Robotics)**
- Principle: a flexible polymer pouch is filled with liquid dielectric and carries partial electrodes. Electrostatic zipping of the electrodes pushes the liquid into the rest of the pouch, so the pouch contracts or expands. Electrodes plus liquid dielectric form a "self-healing capacitor": after dielectric breakdown the liquid refills the breach. — [MPI-IS patent record, US 10,995,779](https://is.mpg.de/publications/keplinger21-p-hydraulically)
- Artimus Robotics' company-stated performance (via a SEMI directory listing): bandwidth from DC to several hundred Hz, more than 1,000 N/kg force-to-weight, more than 300 W/kg power-to-weight, more than 50% strain. No voltage is attached to these figures. — [SEMI member directory](https://semi.org/en/resources/member-directory/artimus-robotics-inc)
- Reviews cite 160 W/kg peak and more than 50 W/kg average specific power for Peano-HASEL. High-strain Peano-HASEL is cited at about 120 W/kg peak. — [search summary of NSF-hosted HASEL papers](https://par.nsf.gov/servlets/purl/10119485)
- A low-voltage electrohydraulic (HALVE-type) actuator reached 50.5 W/kg average at 1,100 V and 75 W/kg at 1,300 V with a 300 g load, with 132.7 W/kg peak at 1,300 V. — [arXiv 2306.00549, "Low Voltage Electrohydraulic Actuators for Untethered Robotics"](https://arxiv.org/pdf/2306.00549)
- A gas-dielectric Peano-HASEL variant reported 33.5 J/kg and 1,600 W/kg using ambient air, and 51.4 J/kg with a gas mixture. This is an outlier and the test conditions are unverified. — [MDPI Biomimetics 10(3):152](https://www.mdpi.com/2313-7673/10/3/152)
- A stretchable thermoplastic HASEL muscle (2024) produced up to 16.3 N of force or 18.0 mm of displacement at 8 kV. — [arXiv 2409.11017](https://arxiv.org/pdf/2409.11017)
- Electrohydraulic musculoskeletal robotic leg (Buchner, Fukushima et al., Katzschmann/ETH and Keplinger/MPI-IS; Nature Communications 15:7634, Sept 2024; DOI 10.1038/s41467-024-51568-3):
  - antagonistic Peano-HASEL pairs
  - gait motions above 5 Hz
  - jumps up to 40% of leg height
  - cost of transport 0.73
  - while squatting, uses 1.2% of the energy of an equivalent electromagnetic motor drive
  - boom-mounted, open-loop force control
  - [ETH project page](https://srl-ethz.github.io/Electrohydraulic-Musculoskeletal-Robotic-Leg/); [MPI-IS](https://is.mpg.de/publications/fukushima24-nc-leg)
- A March 2026 preprint describes a robotic hand driven by Peano-HASEL muscles in the forearm, with tendon and pulley transmission. It is a robot hand, not an orthosis. — [arXiv 2603.24357](https://arxiv.org/html/2603.24357v1)
- A 2026 Politecnico di Milano MSc thesis (Benatti) proposes a tendon-driven soft wrist exosuit and electrohydraulic actuation. Validation results could not be confirmed. — [PoliMi thesis PDF](https://www.politesi.polimi.it/retrieve/79cab6ad-3402-42af-aeb9-41634e4d256b/2026_07_Benatti_Tesi.pdf)
- Maturity: Artimus co-founder Eric Acome said the technology "is not being used at scale in any applications yet". Holding position uses little power. — [Power & Motion article](https://www.powermotiontech.com/mechatronics/electrohydraulics/article/55304224/soft-electrohydraulics-improve-actuation-technology-for-robotics)
- Thin BOPP pouches suffer significant mechanical damage at breakdown, so Peano-HASELs have not yet shown reliable electrical self-healing. — [CU Boulder / UCLouvain-indexed summary in search results](https://web3.arxiv.org/abs/2102.13039)
- Prosthetic finger driven by Peano-HASEL (Yoder et al., Frontiers in Robotics & AI, 2020). — [Frontiers PDF](https://www.frontiersin.org/journals/robotics-and-ai/articles/10.3389/frobt.2020.586216/pdf)

**Dielectric elastomer actuators (DEA)**
- Principle: Maxwell stress squeezes a soft elastomer between compliant electrodes, so it thins and expands in area.
- Commercial stacked DEAs evaluated for rehabilitation exoskeletons gave 21.74 N and 426 W/kg. — [search summary, Advanced Science / related DEA exo paper](https://doaj.org/article/30e83e8ac4ec4758a7d554e2a5061455)
- Detachable multilayer spring-roll DEAs produced only about 3.1° of knee-model flexion/extension at 7 kV (Advanced Science, March 2023). This shows how far DEAs are from knee-scale assist. — [DOAJ record](https://doaj.org/article/30e83e8ac4ec4758a7d554e2a5061455)
- Low-voltage DEAs (Science Robotics, dated 2026 in the search results): 38.4 J/kg and 452 W/kg at a nominal 20 V/µm. A related line of work reports DEAs working at 200 V. — [EBSCO record "Low-voltage and high-output DEAs ... working at 200 volts"](https://www.ebsco.com/articles/science/72dcae68-6958-54b4-aad5-89980ffa756a/low-voltage-and-high-output-dielectric-elastomer-actuators-for-untethered-soft-machines-working-at-200-volts)
- A motor-free soft hip exoskeleton driven by DEA fibers (Chinese team) is described as about 10x better in output than earlier rolled-sheet DEAs. It was tested only in the lab. — [IEEE Spectrum](https://spectrum.ieee.org/soft-exoskeleton-motor-free)
- University of Delaware patent US 12,083,067, "Modular artificial skeletal muscle actuators and exoskeletons powered thereby", claims DEA modules on an exoskeleton frame in elbow and knee configurations. — [USPTO PDF](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/12083067); [Justia](https://patents.justia.com/patent/12083067)
- Reviews say DEAs typically need more than 1 kV. Their low power (a few watts) keeps them non-hazardous when properly insulated. — [PMC8050934 snippet](https://pmc.ncbi.nlm.nih.gov/articles/PMC8050934)

**Shape memory alloy (SMA / nitinol)**
- Principle: Joule heating drives the martensite-to-austenite phase change, so a pre-strained wire recovers its length (about 4–5% contraction for wire). Cooling resets it.
- Energy conversion efficiency is about 5%, work output about 1 J/g (about 1,000 J/kg), density 6.45 g/cc. These come from a secondary, undated source and should be treated as order-of-magnitude. — [Scribd "Introduction to SMA"](https://www.scribd.com/doc/244140852/Introduction-to-Sma)
- Cycle life: "tens of millions of cycles" is reasonable within Dynalloy's guidelines. Higher stress or strain degrades the memory strain. — [Dynalloy Flexinol technical data](https://cdn.robotshop.com/media/d/dyn/rb-dyn-01/pdf/flexinol-technical-data.pdf)
- Optimal stress for long life is 100–150 MPa. — [Fort Wayne Metals actuator wire](https://www.fwmetals.com/products/actuator-wire/)
- A university study measured Flexinol using power that was inconsistent and generally more than 25 times a servo's for the same task. — [UMN conservancy](https://hdl.handle.net/11299/174564)
- A flexible SMA wrist exoskeleton weighed 151 g and produced 1.32 N·m maximum torque. Hand exos driven by elastic elements give small output torque. — [Review of SMA hand exoskeletons, PMC9950102](https://pmc.ncbi.nlm.nih.gov/articles/PMC9950102)
- Routing SMA wire through a flexible sheath shortens cooling time and so raises bandwidth (thesis on SMA soft wearable robots). — [core.ac.uk thesis](https://core.ac.uk/download/387839653.pdf)
- SMA coils have been used in dynamic compression garments, a non-torque wearable application. — [NSF PAR](https://par.nsf.gov/biblio/10370613)

**Twisted and coiled polymer (TCP) / "fishing-line" muscles; CNT yarn muscles**
- Haines et al., "Artificial muscles from fishing line and sewing thread", Science 343(6173):868–872, 21 Feb 2014, UT Dallas (Baughman senior author). Inserting twist into cheap nylon or polyethylene fiber until it coils gives fast, scalable, nonhysteretic, long-life tensile and torsional muscles. — [UT Dallas news](https://news.utdallas.edu/science-technology/researchers-create-powerful-muscles-from-fishing-l); [UOW record](https://ro.uow.edu.au/aiimpapers/1012)
- Strain: about 50% contraction (vs about 20% for natural muscle) is reported in press coverage. A bundle of polyethylene lines lifted 16 lb. Material cost was about $5 for the polymer fiber, versus far more for CNT. — [IEEE Spectrum](https://spectrum.ieee.org/fishing-line-makes-superhuman-artificial-muscles); [UTD news](https://news.utdallas.edu/science-technology/researchers-create-powerful-muscles-from-fishing-l)
- Efficiency is about 1% (iGrab hand orthosis, UT Dallas). Locking mechanisms in the orthotic and prosthetic devices significantly improved effective efficiency. — [iGrab thesis, UTD repository](https://utd-ir.tdl.org/items/5553d3ac-2154-4c12-81c9-0286135f7776)
- iGrab used six 2-ply TCP muscles, 1.35 mm diameter and 380 mm long, and achieved full finger flexion within 2 s using pulsed actuation. — [UTD repository](https://utd-ir.tdl.org/items/5553d3ac-2154-4c12-81c9-0286135f7776)
- A woven-fabric TCP mesh reached 11.28 N maximum force, 12.23% maximum stroke and 1.8% efficiency. — [Actuators (MDPI) via DOAJ](https://doaj.org/article/19d248f2fc224e04a6e255bcb66b4610)
- Dublin City University built a textile glove actuated by nylon fishing-wire TCP. Efficiency numbers were not retrieved. — [DCU PDF](https://doras.dcu.ie/31016/1/2024338951.pdf)
- A 3D-printed lightweight orthotic device using TCP (SPIE 10164, 2017). — [SPIE](https://journals.spiedigitallibrary.org/conference-proceedings-of-spie/10164/1016428/Design-of-a-3D-printed-lightweight-orthotic-device-based-on/10.1117/12.2260266.full)
- UT Dallas licensed mandrel-wrapped muscle technology to a clothing maker. The fibers went into jackets worn by the US team at the 2022 Winter Olympics; the manufacturer is not named in the sources. — [Dallas Innovates](https://dallasinnovates.com/ut-dallas-researchers-create-low-cost-artificial-muscles-that-could-power-the-future-of-smart-clothing-and-robotics/); [nano.gov](https://www.nano.gov/nni-news/artificial-muscles-spring-into-action-with-mandrel-free-fabrication-technique/)

**Liquid crystal elastomers (LCE)**
- Principle: heating, or light, disorders the nematic phase, so an aligned LCE contracts along the director.
- Electrospun LCE microfibers (UCSD): about 60% strain, response under 0.2 s, 400 W/kg, more than 1 million cycles at maximum strain. Fast temperature switching is the practical limit. — [IEEE Spectrum](https://spectrum.ieee.org/artificial-muscle-from-new-microfibers); [AAAS](https://www.aaas.org/news/electrically-spun-artificial-fibers-match-performance-human-muscle-fibers)
- Graphene-percolated LCE fibers (Nature Nanotechnology, 2022): 650 J/kg work capacity and 293 W/kg, about 17x and 6x human muscle. — [Nature Nanotech PDF s41565-022-01220-2](https://www.nature.com/articles/s41565-022-01220-2.pdf)
- 2025 Yale (Kramer-Bottiglio lab): adding Field's-metal particles to LCE raises actuation stress and gives variable stiffness, with a 5x force increase through mechanical intervention. — [Eristoff 2025 PDF](https://www.eng.yale.edu/faboratory/publications\journal\2025\Eristoff%20-%202025%20-%20Enhanced%20actuation%20stress%20in%20variable%20stiffness%20liquid%20crystal%20elastomers.pdf)
- Joule-heated LCE fibers can be driven directly by current and actuate in under a second. — [review, PMC9646516](https://pmc.ncbi.nlm.nih.gov/articles/PMC9646516)
- Related patents: "Nematic elastomer fiber with mechanical properties of a muscle", US 7,122,598 and US 7,794,834. — [USPTO 7122598](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/7122598); [USPTO 7794834](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/7794834)

**Electrostatic film / zipping / electro-ribbon (Taghavi, Rossiter, Bristol / Imperial)**
- Electro-ribbon actuators (Science Robotics 2018) lift 1,000x their own weight, contract by 99.8%, and match muscle in specific energy and power. — [core.ac.uk PDF](https://core.ac.uk/download/195283656.pdf)
- Dielectrophoretic liquid zipping (DLZ): about 70% efficiency and about 100 W/kg. — [core.ac.uk PDF](https://core.ac.uk/download/323962339.pdf)
- The electro-lattice actuator reached only 184 Pa of stress, showing that stress is the weakness. A 2024 modular origami variant gave 1.03 N per layer, 64.7% efficiency and 2.775 W/kg. — [OUCI](https://ouci.dntb.gov.ua/works/4O53Gmm9); [Adv. Intell. Syst. 2024 via DOAJ](https://doaj.org/article/8fe8015023f442bdb16c4a4d2a011c20)
- A 2026 optically sensorized electro-ribbon actuator (OS-ERA) has been preprinted. — [arXiv 2602.17474](https://arxiv.org/html/2602.17474)
- A self-locking high-contraction electro-ribbon has been characterised (Bristol). — [Bristol research portal](https://research-information.bris.ac.uk/en/publications/characterisation-of-self-locking-high-contraction-electro-ribbon-/)

**Graphene-oxide fiber actuators (for comparison):** 929 W/kg and 2.62 MPa. — [Springer, Adv. Compos. Hybrid Mater. s42114-024-00988-2](https://link.springer.com/article/10.1007/s42114-024-00988-2)

### Inferences
- **Hand/finger/wrist (about 0.1–2 N·m, slow motion acceptable):** SMA and TCP are viable today. Demonstrated devices include the 1.32 N·m SMA wrist exo and the TCP iGrab orthosis with 2 s flexion. The costs are 1–5% efficiency, heat next to the skin, and slow cooling (seconds), so a clutch or lock is important (iGrab's lock was the key efficiency gain).
- **Knee/hip (tens of N·m at about 1 Hz gait):** No artificial muscle is wearable-ready. HASEL has the right bandwidth, power density and holding efficiency on paper, and the robot leg works. But single actuators give only tens of N, so a knee would need large stacks, and the 6–10 kV drive and electrical breakdown and puncture risk on a body remain unsolved. DEA results (3° of knee motion at 7 kV) are far short. Within 3–7 years, the likeliest path is HASEL or low-voltage DEA (200 V-class) stacks in tendon-driven soft exosuits, possibly combined with electrostatic clutches.
- Background knowledge (unverified here):
  - **IPMC:** less than 1–3 V drive, but very low stress (on the order of 10s of kPa to a few MPa at tip), slow, and limited by water loss. Not viable for joints.
  - **Piezo stacks:** 0.1% strain, very high stress (10s of MPa), kHz bandwidth, 100–1,000 V. Useful only through amplification, such as inchworm or ultrasonic motors (examples: PiezoMotor, Physik Instrumente). Not a muscle replacement.
  - **Magnetic shape memory (Ni-Mn-Ga):** about 6% strain, low stress (about 1–3 MPa), needs bulky electromagnets. Poor fit for wearables.
  - **CNT yarn muscles:** high power on paper (Lima et al. Science 2012, reported tens of kW/kg for paraffin-filled yarn), but expensive and low efficiency.
- The "HAXEL" named in the brief turned up no sources in this session. It may be a misnomer for HASEL, HALVE, or a newer variant.

### Gaps
- No full-text table from the Mirvakili & Hunter review (Adv. Mater. 2018, DOI 10.1002/adma.201704407) or Shi & Yeatman (Microsystems & Nanoengineering 2021). Both fetches were blocked.
- No peer-reviewed 2025–2026 HASEL- or DEA-powered human-worn knee or hip exo with measured assist torque was found.
- Artimus product datasheets (force per unit, voltage, cycle life, price) were not found online.
- IPMC, piezo inchworm, MSMA and CNT-yarn figures were not re-verified in this session.

---

## Q2. Which can be made at home safely (consumer FDM printer such as a Bambu Lab H3C, multi-material; DIY)?

### Takeaway
TCP nylon-line muscles and SMA wire or springs are the safest, cheapest options for home builds: low voltage (a few to about 24 V), so the main hazards are heat and current. The printer is useful for jigs, pulleys, glove or orthosis frames and tendon routing, not for printing the actuator itself. HASEL pouches can be built at home, but they need kV supplies and are only for experienced builders who have proper high-voltage safety in place. DEAs and LCEs need materials and processes (pre-stretched VHB with carbon grease electrodes; LCE chemistry) that are possible but less reliable.

### Cited Findings
- **TCP DIY:** Brandon T. Wood's Hackaday Prize 2018 entry twists nylon fishing line on a jig until it coils tightly, then wraps nichrome wire around it as a heater. Reported contraction was up to 30%. A later log gave 16.5% unannealed versus 13% annealed (results conflict). He powered it with many AAA batteries. — [Hackaday 2018](https://hackaday.com/2018/07/11/robotic-muscles-from-fishing-line-and-nichrome); [hackaday.io project 157004](https://hackaday.io/project/157004-material-linear-actuator-for-robotics)
- The original UT Dallas method is simply twisting regular fishing line under tension until it curls into a tight spring, with about $5 of material. — [Hackaday 2014](https://hackaday.com/2014/02/21/researchers-create-synthetic-muscle-100-times-stronger-than-the-real-thing); [UTD](https://news.utdallas.edu/science-technology/researchers-create-powerful-muscles-from-fishing-l)
- MIT also developed a nylon muscle variant. — [Digital Trends](https://digitaltrends.com/cool-tech/mit-nylon-muscle)
- **HASEL DIY:**
  - CU Boulder's 2019 HASEL toolkit lets a "broad audience" build HASELs for a few hundred dollars, using canola oil, thin plastic films and tools such as an inexpensive 3D printer. — [CU Boulder news](https://www.colorado.edu/mechanical/2019/07/15/toolkit-allows-broad-audience-make-artificial-muscles)
  - Acome et al. describe laser-engraver heat-sealing and cutting of polypropylene for fast, customizable HASELs. — [arXiv 2102.13039](https://web3.arxiv.org/abs/2102.13039)
  - The pouches use the same cheap plastic as potato-chip bags, filled with insulating liquid similar to canola oil. — [National Geographic](https://www.nationalgeographic.com/science/article/university-scientists-create-artificial-muscle-hasel-actuator-spd)
  - A UCLouvain thesis covers heat-sealing, filling and electrode placement for Peano-HASELs. — [UCLouvain thesis](https://thesis.dial.uclouvain.be/bitstreams/538757c1-aec7-4f8b-a7cc-3e6c6bc4951a/download)
  - CMU course notes on impulse- and laser-sealing plastic actuators cover LDPE, not BOPP. — [CMU impulse sealing](https://courses.ideate.cmu.edu/16-376/s2024/text/hardware/impulse-sealing.html); [CMU laser welding](https://courses.ideate.cmu.edu/16-376/s2022/ref/text/hardware/laser-welding.html)
- HASELs normally run at kilovolts. Research prototypes use 6–8 kV: 16.3 N at 8 kV, for example. — [arXiv 2409.11017](https://arxiv.org/pdf/2409.11017)
- **SMA DIY:** Flexinol wire is sold off the shelf with current and force charts by diameter, and lasts tens of millions of cycles within guidelines. — [Flexinol datasheet](https://cdn.robotshop.com/media/d/dyn/rb-dyn-01/pdf/flexinol-technical-data.pdf)
- 3D-printed TCP orthosis precedent: SPIE 2017. — [SPIE](https://journals.spiedigitallibrary.org/conference-proceedings-of-spie/10164/1016428/Design-of-a-3D-printed-lightweight-orthotic-device-based-on/10.1117/12.2260266.full)
- Electroactive polymer sheets (ShapeShift) have been sold to makers. — [Make](https://makezine.com/2012/01/26/shapeshift-electroactive-polymer-sheets)

### Inferences
- **Safety ranking for home use, safest first:**
  1. TCP: low voltage. Hazards are hot nichrome or silver-coated wire (about 100–180 °C on nylon) and burns. Insulate from skin with a sleeve.
  2. SMA: low voltage, high current (hundreds of mA to A). Wire reaches about 70–90 °C.
  3. Electro-ribbon and DEA: kV supply needed.
  4. HASEL: 6–10 kV.
  The kV options need commercial current-limited HV modules (µA range), full encapsulation, and should not be worn on the body as DIY builds.
- On a Bambu-class multi-material FDM printer:
  - print TPU/PLA/PETG glove frames, Bowden-tendon anchors, pulleys and TCP twisting jigs
  - print the 3D-printed heat-seal tool described in the CU toolkit
  - printed nylon (PA) filament could in principle be twisted into TCP, but this is unverified
  - no printer can print a working actuator directly
- Background knowledge (unverified here): typical DIY TCP drive is a few to 12 V through a MOSFET with PWM. Silver-coated sewing thread is a common alternative heater to nichrome.

### Gaps
- No found DIY guide reports measured force or efficiency for a home-built HASEL.
- No source confirms TCP made from 3D-printer filament.
- CU's toolkit page (hasel.dev or similar) could not be fetched, so its exact link and contents are unconfirmed.

---

## Q3. Key patents and expiry

### Takeaway
The foundational SRI DEA patents (filed in 1998–2000) have expired. The UT Dallas TCP and CNT-muscle family (priority 2012–2013) and the CU Boulder HASEL family (priority around 2017) remain active and should run until about 2033–2034 and 2038, respectively. For personal, non-commercial use this matters little, but any product would need licenses (Lintec for CNT; Artimus for HASEL).

### Cited Findings
- **SRI DEA:** US 6,545,384 B1, "Electroactive polymer devices", inventors Ronald E. Pelrine and Roy D. Kornbluh, original assignee SRI International. PCT priority 1998, US application 2000. Google Patents status: "Expired – Lifetime". Litigated in D.N.J. 1:18-cv-01751. The German counterpart DE60037433T2 is also expired. — [Google Patents US6545384](https://patents.google.com/patent/US6545384); [DE60037433T2](https://patents.google.com/patent/DE60037433T2/enExample); [Justia: SRI assignee list](https://patents.justia.com/assignee/sri-international-a-california-corporation)
- **UT Dallas TCP / CNT-yarn family:**
  - US 9,903,350, "Coiled and non-coiled twisted polymer fiber torsional and tensile actuators", application 14/418,811, granted 27 Feb 2018. Claim 1 covers a thermally powered coiled polymer fiber tensile actuator. — [USPTO PDF](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/9903350); [uspto.report](https://uspto.report/patent/grant/9903350)
  - US 9,784,249, "Coiled and non-coiled twisted nanofiber yarn torsional and tensile actuators" (divisional). — [USPTO PDF](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/9784249)
  - US 10,480,491, "Coiled, twisted nanofiber yarn and polymer fiber torsional actuators". — [USPTO PDF](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/10480491)
  - US 11,143,169, "Coiled and twisted nanofiber yarn and polymer fiber actuators" (wire, radiation or chemical heating). — [Justia](https://patents.justia.com/patent/11143169)
  - US 11,629,705, "Polymer fiber actuators". — [USPTO PDF](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/11629705)
  - US 12,473,896, "Thermally-powered polymer fiber actuators and articles including same". — [USPTO PDF](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/12473896)
  - US 10,982,739, "Bi-stable actuator devices" (related). — [USPTO PDF](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/10982739)
- **Lintec:** Lintec of America holds an exclusive license (2015) to UT Dallas CNT sheet, yarn and ribbon fabrication methods, and runs the Nano-Science & Technology Center in Richardson, TX. Lintec's center is a co-applicant on some twisted CNT yarn patent applications. — [UTD news](https://news.utdallas.edu/?p=10738); [News-Medical](https://www.news-medical.net/news/20150209/Lintec-to-commercialize-carbon-nanotubes-developed-at-UTD.aspx)
- **HASEL family (Keplinger, Acome, Kellaris, Mitchell; Univ. of Colorado):**
  - US 10,995,779 (granted 4 May 2021) — [MPI-IS](https://is.mpg.de/publications/keplinger21-p-hydraulically)
  - US 11,408,452 (9 Aug 2022; shell with active and inactive areas) — [MPI-IS](https://is.mpg.de/publications/pct-us2022-11408452)
  - US 11,795,979 B2 (24 Oct 2023) — [MPI-IS](https://is.mpg.de/publications/pct-us2023-11795979)
  - Zipping-mechanism family, with Timothy Morrissey added as inventor: US 2021/0003149 A1, granted as US 11,486,421 B2 (1 Nov 2022). — [MPI-IS](https://is.mpg.de/publications/pct-us2022-11486421)
- **Artimus Robotics Inc.** is a patent assignee in its own right, for example US 2024/0060519, "Performance improvements for soft hydraulic electrostatic zipping actuators". — [Justia](https://patents.justia.com/patent/20240060519); [Artimus assignee list](https://patents.justia.com/assignee/artimus-robotics-inc)
- **University of Delaware DEA exoskeleton:** US 12,083,067. — [Justia](https://patents.justia.com/patent/12083067)
- **LCE muscle fiber:** US 7,122,598 and US 7,794,834. — [USPTO](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/7122598)

### Inferences
- Expiry estimates use the US 20-year-from-earliest-non-provisional/PCT-filing rule. They are not checked against USPTO maintenance-fee or patent-term-adjustment records.
  - US 6,545,384: about 2020, already expired (consistent with Google's label).
  - UT Dallas TCP family: PCT around Aug 2013, so roughly 2033. Continuations inherit the date; US 12,473,896 may have a different priority.
  - HASEL US 10,995,779: PCT around 2018, so roughly 2038.
  - Zipping-HASEL US 11,486,421: around 2039–2040.
  - The nematic-fiber patents US 7,122,598 and US 7,794,834 date from the early 2000s, so they are probably expired or expiring around 2024–2027 (unverified).
- Basic nitinol SMA material and actuator patents (Buehler/Naval Ordnance Lab, 1960s; early Dynalloy wire patents) are long expired. This is background knowledge, unverified here.
- Personal, non-commercial home building of TCP or HASEL is generally low risk in practice. Note, though, that US law has no broad experimental-use exemption for personal practical use.

### Gaps
- Assignee and inventor fields, and legal status, for the UT Dallas TCP patents could not be confirmed: the Google Patents fetch was blocked. The assignee is presumably the Board of Regents, University of Texas System, possibly with Lintec as co-assignee on some.
- No specific SMA actuator patent numbers relevant to soft exosuits were found.
- Expiry dates need confirmation in USPTO Patent Center.
