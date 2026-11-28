# Compliant, Variable-Stiffness and Clutch/Brake-Based Actuation for Exoskeleton Joints

Research note (as of 2026-11-28). Method caveat: the session's network blocked full-text fetches from patents.google.com, arxiv.org, pmc.ncbi.nlm.nih.gov and andrew.cmu.edu. Every number below comes from search-result abstracts and snippets of the primary sources linked. Treat figures as abstract-level. Where a number would need the full text, it is listed under Gaps.

## How much do compliance and clutches reduce motor size/energy for gait-assist and lifting-assist?

### Takeaway
A clutched spring in parallel with the joint can do useful gait work with no motor at all. The Collins/Wiggin/Sawicki unpowered ankle exo cut walking metabolic cost by 7.2 ± 2.6%. Adding parallel or clutchable elasticity to powered joints cuts motor peak torque and energy by large amounts, roughly 30 to 90% depending on joint and task: about 70% less electrical energy for a clutchable SEA knee in simulation, up to 31% lower peak torque and 36% lower RMS power at the hip, and up to 52 to 90% in optimisation studies. Electrostatic clutches let you do this for milliwatts, about 0.6 mW in Diller 2016.

### Cited Findings

**Quasi-passive / clutched springs (gait)**
- Collins, Wiggin & Sawicki, "Reducing the energy cost of human walking using an unpowered exoskeleton," Nature 522:212–215 (2015), DOI 10.1038/nature14288. It cut net metabolic cost of walking by 7.2 ± 2.6% in healthy users while using no chemical or electrical energy. — [Nature author manuscript via IDEAS/RePEc](https://ideas.repec.org/a/nat/nature/v522y2015i7555d10.1038_nature14288.html); [PDF](https://cbid.gatech.edu/wp-content/uploads/2018/09/Collins-Wiggin-Sawicki-2015.pdf)
- Mechanism of that exo:
  - A mechanical clutch holds a spring so the spring is stretched and relaxed by the ankle while the foot is on the ground. The spring acts in parallel with the calf muscles.
  - Metabolic rate first fell, then rose, as spring stiffness increased, so an intermediate stiffness worked best.
  - Wearing the exo without a spring did not measurably raise energy cost.
  - [Collins et al. 2015](https://cbid.gatech.edu/wp-content/uploads/2018/09/Collins-Wiggin-Sawicki-2015.pdf); [PMC record](https://pmc.ncbi.nlm.nih.gov/articles/PMC4481882)
- Sawicki on the 7% saving: "like taking off a 10-pound backpack." — [NC State news](https://news.ncsu.edu/2015/04/device-helps-walking-efficiency)
- MIT Biomechatronics (Elliott, Marecki, Herr) built a clutch–spring knee exoskeleton for running. It is a parallel leg spring with a clutch that disengages the spring in swing so it does not hinder leg motion. Lower metabolic cost was hypothesised to come from reduced plantarflexor and knee-extensor activation. — [Design of a Clutch–Spring Knee Exoskeleton for Running (MIT)](https://aspirin.media.mit.edu/biomechatronics/wp-content/uploads/sites/8/2016/04/Design-of-a-Clutch–Spring-Knee-Exoskeleton-for-Running.pdf)
- Clutchable series-elastic actuator (CSEA; Rouse, Mooney, Martinez-Villalpando, Herr): a clutch in parallel with the motor lets a tuned series spring carry stance loads. In simulation, the CSEA knee needed 70% less electrical energy than a conventional SEA. — [MIT DSpace PDF](https://dspace.mit.edu/bitstream/handle/1721.1/81164/Herr_Clutchable%20series-elastic.pdf;sequence=1)
- Wang et al. (2026, Biomimetic Intelligence and Robotics) built a quasi-passive knee exo with clutched elastic actuators: an MR fluid clutch plus a torsional spring. It stores energy in stance knee flexion, returns it in extension, and disengages the spring in swing. — [journal.hep.com.cn](https://journal.hep.com.cn/bir/EN/10.1016/j.birob.2026.100294)

**Parallel elasticity on powered joints**
- Sarcos patent examples: a parallel quasi-passive elastic actuator reduces modelled knee peak torque from about 100 N·m to about 20–25 N·m during gait. These are modelled examples in the patents, not measured data. — [US10821614 PDF (USPTO)](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/10821614); [US10765537 PDF](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/10765537)
- Lower-limb exo with parallel elastic actuation (Actuators, 2021): hip peak torque fell by up to 31% and RMS power by up to 36%. — [DOAJ, Actuators Apr 2021](https://doaj.org/article/7757095148754c089989dd0076e9f4cc)
- Leeds/White Rose actuation study for older-adult assistive exos:
  - Parallel elastic elements cut torque and power needs by up to 90% for some activities of daily living.
  - Optimised power consumption was up to 52% lower than with rigid actuation.
  - [White Rose eprint](https://eprints.whiterose.ac.uk/202691/1/actuation_system_gallery_proof.pdf)
- arXiv 2409.08889 (parallel-spring knee exo design framework): the effort reduction depends on task, spring stiffness and preload. — [arXiv](https://www.arxiv.org/pdf/2409.08889v3)

**Electrostatic clutch energy budget**
- Diller, Majidi & Collins, ICRA 2016, "A lightweight, low-power electroadhesive clutch and spring for exoskeleton actuation":
  - Peak torque about 7.3 N·m on an average step at 0.6 mW.
  - About 3× the torque density and about two orders of magnitude lower power per unit torque than other electrically controllable clutches.
  - Clutch assembly about 26 g; returned about 95% of stored spring energy.
  - [Diller 2016 ICRA PDF](https://www.andrew.cmu.edu/user/shc17/Diller_2016_ICRA.pdf); [Digital Trends](https://digitaltrends.com/cool-tech/exoskeleton)
- Diller's CMU PhD thesis claims about 10× lower weight and about 1000× lower power than conventional clutches. The baseline is likely different from the paper's. — [KiltHub thesis](https://kilthub.cmu.edu/articles/thesis/Design_Characterization_and_Implementation_of_Lightwieght_and_Energy-Efficient_Electroadhesive_Clutches_for_Robotics/7571279)
- Press coverage: one Digital Trends article said "half the power," which conflicts with the paper's "two orders of magnitude lower power per unit torque." Use the paper's figure. — [Digital Trends](https://digitaltrends.com/?p=998127)

**Lifting / back-assist**
- Patents describe back or lean-assist wearables where a clutch switches load into a stiffer elastic path to raise assistance. Examples: "Wearable assistance devices and methods of operation" US11980563 / US12721744, and "Electrolaminate clutches for an exosuit system" US10906168. — [US11980563](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/11980563); [US12721744](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/12721744); [US10906168](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/10906168)
- An ASU FURI (Spring 2025) undergraduate project is building an electroadhesive clutch into a variable-stiffness back-support device to cut power draw. It is research-stage only. — [ASU FURI](https://forge.engineering.asu.edu/furiproject/energy-efficient-electroadhesive-clutch-for-variable-stiffness-back-support-devices)

### Inferences
- For a DIY gait exo, the evidence supports these sizing rules:
  - A clutched or parallel spring at the ankle or knee carrying the stance-phase "spring-like" moment can cut motor peak torque by about 3–5× (100 → 20–25 N·m in Sarcos's knee model).
  - Electrical energy falls by tens of percent, about 70% in the CSEA simulation.
  - The motor is then sized for swing and push-off timing rather than stance loads.
- Lifting assist (back/hip) is more quasi-static and repetitive than gait. Clutched springs should help most there because a held deflection costs no energy with a ratchet or electrostatic clutch, unlike a motor holding torque. I found no measured percentage for lifting tasks.
- The 7.2% saving from the unpowered exo is comparable to what many early powered ankle exos achieved. That is a strong argument for trying passive or quasi-passive designs first.

### Gaps
- No measured, peer-reviewed motor-downsizing percentage for clutched-spring lifting/back exos was found, only patents and student projects.
- Wang et al. 2026 metabolic and torque numbers were not visible in snippets.
- The MIT clutch–spring running knee result was only a hypothesis in the snippet. The measured metabolic outcome was not confirmed.

---

## Fact sheets per actuator type (principle, density, bandwidth, efficiency, safety, power, cost, open designs, joint fit)

### Takeaway
Per type:
- **SEA:** the mature, patent-free baseline (Pratt/Williamson 1997 patent expired) with open 3D-printed designs.
- **MR actuators (Exonetik):** the high-bandwidth, highly backdrivable option. Above 70 Hz force bandwidth and a torque-to-inertia ratio about 150× conventional are claimed. They are heavily patented and need purchased fluid.
- **Electrostatic/electroadhesive clutches:** the lightest and lowest-power way to lock springs (26 g, 0.6 mW). They are mostly built from purchased films.
- **Ratchet/pawl or solenoid clutches:** the easiest to 3D print.
- **VSAs:** add mechanical complexity for limited benefit in DIY exos.
- **ER devices:** mostly historic brake/damper uses.

### Cited Findings

#### 1. Series Elastic Actuator (SEA)
- **Principle and patent:** a spring between gearmotor and load. Measuring spring deflection gives force control, shock tolerance and low output impedance.
  - US5650704 "Elastic actuator for precise force control," inventors Gill A. Pratt and Matthew M. Williamson, assignee MIT, granted 1997-07-22.
  - Google Patents lists it as "Expired – Lifetime."
  - [Google Patents US5650704](https://patents.google.com/patent/US5650704); [OSTI record](https://www.osti.gov/doepatents/biblio/871062-elastic-actuator-precise-force-control)
- **Related expired spring patent:** US5910720 "Cross-shaped torsional spring." — [Google Patents](https://patents.google.com/patent/US5910720); [OSTI](https://www.osti.gov/biblio/6183560)
- **OpenSEA (Frontiers in Robotics & AI 2025; Jenks, Levan, Stefanovic, Univ. at Buffalo):**
  - Fully 3D-printed planetary-gear SEA with a torsional spring for an elbow rehab exo, built around a 4.12 N·m, 26 RPM motor.
  - Mean total system compliance 14.80° and 22.22° (two configurations).
  - FEA stresses of 50 and 60.2 MPa, judged within PLA's flexural range.
  - Designs are publicly available.
  - [Frontiers full text](https://www.frontiersin.org/articles/10.3389/frobt.2025.1528266/full); [PMC](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC11906680/)
- **madhephaestus/SeriesElasticActuator (GitHub):** CAD generator for SEA modules. Releases include a BOM and printable files; it recommends 60% infill. — [GitHub](https://github.com/madhephaestus/SeriesElasticActuator)
- **jkugalde/N20-SEA-module:** a 3D-printed spiral torsion spring on an N20 motor shaft. Torque is inferred from deflection. — [GitHub README](https://github.com/jkugalde/N20-SEA-module/blob/main/README.md)
- **Hackaday.io "3D printed robot actuator":** project with SEA CAD logs. — [Hackaday](https://hackaday.io/project/157812-3d-printed-robot-actuator/log/154407-series-elastic-actuator-cad/discussion-114876)
- **Univ. of Michigan Neurobionics Lab compact torsion spring (IEEE/ASME TMECH 2024):**
  - A camshaft engages a ring of radial cantilever flexure teeth.
  - The open-source design tool produces custom springs in minutes.
  - Four springs were tested; measured performance closely matched specs.
  - [Lab page](https://neurobionics.robotics.umich.edu/research/wearable-robotics/compact-spring-design); [NSF PAR paper](https://par.nsf.gov/servlets/purl/10536121)
- **MIT planar maraging-steel torsion spring (US20170241497A1, Mooney et al.):**
  - Rated at least 100 N·m for knee prostheses and exos.
  - The thesis design predicts 112 mm diameter, 5 mm width, 98 g.
  - [Google Patents](https://patents.google.com/patent/US20170241497A1/en); [MIT DSpace](https://dspace.mit.edu/handle/1721.1/103842)
- **Low-cost torsional spring for an ES-RSEA (Sensors 2023):** a low-cost, efficient torsion-spring design. — [MDPI Sensors](https://mdpi.com/1424-8220/23/7/3705)
- **SEA bandwidth:** per an Exonetik-coauthored IROS paper, MR actuators reach about 18–25 Hz. SEAs are usually lower because the series spring limits large-force bandwidth. I did not obtain a sourced SEA bandwidth number in this session. — [IROS paper](https://ras.papercept.net/images/temp/IROS/files/2634.pdf)

#### 2. Variable Stiffness Actuators (VSA: MACCEPA, AwAS, VSA-Cube)
- **MACCEPA:** stiffness is set by changing spring pretension (preload). It is used in walking exoskeletons and ankle orthoses, valued for simple control plus wearability and safety. A 2-DOF MACCEPA variant was published in Actuators (2014). — [MDPI Actuators 3(2):20](https://mdpi.com/2076-0825/3/2/20)
- **Two design classes:**
  - Preload-changing, e.g. MACCEPA 2.0.
  - Transmission-ratio-changing, e.g. AwAS / AwAS-II, which use a linear spring with a moving lever-arm pivot for a wide stiffness range.
  - [White Rose, Wang et al. IEEE](https://eprints.whiterose.ac.uk/209472/1/Wang%20et%20al%20elastic%20actuator%20IEEE.pdf); [SEA2 TMECH](https://eprints.whiterose.ac.uk/212191/1/SEA2_TMECH.pdf)
- **VSA-Cube (Univ. of Pisa):** appears only in VSA survey lists in my results. — [UniPi TMech](https://arpi.unipi.it/retrieve/e0d6c931-1cd9-fcf8-e053-d805fe0aa794/TMech-final.pdf)
- **VariLeg (CYBATHLON):** a MACCEPA-based exo with characterisation results, referenced in a JNER figure. — [JNER](https://jneuroengrehab.biomedcentral.com/articles/10.1186/s12984-018-0360-4/figures/7)

#### 3. Parallel Elastic Actuators (PEA) and quasi-passive clutched joints
- **Sarcos patent family "Clutched joint modules having a quasi-passive elastic actuator for a robotic assembly":**
  - US10821614 B2, granted 2020-11-03, application 15/810,102, inventors Fraser M. Smith and Marc X. Olivier.
  - US11772283 B2, a continuation (application 17/087,544; publication US20210046660). Embodiments include a torsional coil spring.
  - US11926044 (method of operation).
  - EP3326761A1 and EP3978199A1 (published 2022-04-06).
  - [Justia US10821614](https://patents.justia.com/patent/10821614); [Google Patents US11772283](https://patents.google.com/patent/US11772283); [USPTO PDF US11926044](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/11926044); [EPO EP3978199](https://data.epo.org/gpi/EP3978199A1); [EPO EP3326761](https://data.epo.org/gpi/EP3326761A1)
- **Sarcos US10919161 B2 "Clutched joint modules for a robotic system":** Google Patents lists it as expired for non-payment of fees. — [Google Patents](https://patents.google.com/patent/US10919161)
- **Related Sarcos tunable quasi-passive actuator patents (with internal valves):** US10765537, US10828767, US11759944, US11981027. — [US10765537](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/10765537); [US11981027](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/11981027)
- **Earlier art:**
  - US7393335 "Metabolically efficient leg brace." — [USPTO PDF](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/7393335)
  - US11638673 "Hip-knee passive exoskeleton device based on clutch time-sharing control." — [USPTO PDF](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/11638673)
- **OpenMonopedal:** an open-source leg with 3D-printed cycloidal actuators plus passive elastic actuation. — [awesome.ecosyste.ms entry](https://awesome.ecosyste.ms/projects/github.com%2Fadvrhumanoids%2Fopenmonopedal)

#### 4. Ratchet/pawl mechanical clutch (Collins ankle exo type)
- **Collins/Wiggin/Sawicki 2015:** the clutch passively engages the spring during ground contact and disengages it in swing. It uses no electrical energy, and the metabolic saving was 7.2%. — [Collins et al. 2015 PDF](https://cbid.gatech.edu/wp-content/uploads/2018/09/Collins-Wiggin-Sawicki-2015.pdf)
- **Wrap-spring clutch plus gas spring:** a Pillai thesis uses this for stance-assist knee devices (referenced in search results for quasi-passive knee designs). — [eScholarship](https://escholarship.org/content/qt90s4f134/qt90s4f134.pdf)

#### 5. Electrostatic clutch (Diller/Collins, CMU)
- **Performance:** about 26 g, about 7.3 N·m ankle-exo torque, 0.6 mW, about 3× torque density, about 100× lower power per torque than other controllable clutches. — [Diller 2016](https://www.andrew.cmu.edu/user/shc17/Diller_2016_ICRA.pdf)
- **Materials:** aluminium-sputtered BOPET (Mylar) film electrodes with a dielectric coating; the film is strong enough to carry the load itself. Patent text also describes a ceramic-polymer dielectric layer. — [US10355624 PDF](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/10355624); [US10554154 PDF](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/10554154)
- **Patents (CMU; inventors Majidi, Collins, Diller):**
  - US10554154 B2: filed 2019-07-16 (application 16/513,593), granted 2020-02-04. Earliest priority is PCT/US2015/055005 (2015-10-09).
  - Family: US10355624, US10749450 (listed active on Google Patents), US10998835 (granted 2021-05-04), US2019/0363648.
  - A later "Electrostatic clutch" grant, US12463563 B2 (2025-11-04), also appears.
  - [Google Patents US10554154](https://patents.google.com/patent/US10554154); [Google Patents US10749450](https://patents.google.com/patent/US10749450); [uspto.report US10998835](https://uspto.report/patent/grant/10,998,835); [USPTO Gazette US12463563](https://patentsgazette.uspto.gov/week44/OG/html/1540-1/US12463563-20251104.html); [Justia, inventor Stuart Diller](https://patents.justia.com/inventor/stuart-diller)

#### 6. Electroadhesive clutches (newer generation)
- **EPFL (Hinchet & Shea 2019) textile electrostatic clutch:**
  - 21 N/cm² shear at 300 V, about 11× other electrostatic clutches.
  - About 30 mg/cm²; P(VDF-TrFE-CTFE) dielectric with an AC drive waveform.
  - [EPFL infoscience](https://infoscience.epfl.ch/record/273488); [EPFL lab page](https://www.epfl.ch/labs/lmts/lmts-research/haptics/textile-clutch)
- **Penn (Science Robotics 7(72), 2022):** 63× more force capacity per unit electrostatic force than rival electroadhesive clutches, working at 125 V. — [Hackster coverage](https://www.hackster.io/news/stronger-soft-robotics-can-carry-your-apples-and-may-boost-virtual-reality-s-realism-0be55099680b); [NSF PAR](https://par.nsf.gov/servlets/purl/10450498)
- **Northwestern (Science Advances, Feb 2025), multilayer electroadhesive clutch:** 22 N on 1 cm² at 100 V. — [Northwestern news](https://www.mccormick.northwestern.edu/news/articles/2025/02/redesigning-electroadhesive-clutches-for-robotics-and-wearable-devices/)
- **Ionoelastomer-heterojunction clutch (Advanced Materials):** 102 N/cm², about 5× prior best per area, at ±7.5 V (about 40× lower voltage). — [NSF PAR](https://par.nsf.gov/biblio/10476826-lowvoltage-highforce-capacity-electroadhesive-clutch-based-ionoelastomer-heterojunctions)
- **Three-phase electrostatic clutch with variable mechanical impedance:** UNIST, Advanced Science 2025. — [UNIST PDF](https://scholarworks.unist.ac.kr/bitstream/201301/88319/2/Advanced%20Science%20_%202025%20_%20Lee%20_%20A%20Three%e2%80%90Phase%20Electrostatic%20Clutch%20with%20Variable%20Mechanical%20Impedanc.pdf)
- **Related patents:** "Electroadhesive actuators with extended life" US12329218 and "Encasement for electroadhesive clutch" US12283901. — [US12329218](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/12329218); [US12283901](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/12283901)

#### 7. Magnetorheological (MR) clutches, brakes, dampers and Exonetik MR actuators
- **Exonetik 30 N·m MR actuator in an elbow rehab orthosis (MDPI Actuators 2026, Plante et al.):**
  - Torque-to-inertia ratio about 150× that of conventional actuators of equal torque and mass.
  - Force-control bandwidth about 10× higher, above 70 Hz for position and force control.
  - [MDPI Actuators 15(3):158](https://www.mdpi.com/2076-0825/15/3/158/htm)
- **MR actuators in a hip-level supernumerary leg (IROS, Exonetik co-author):** about 18–25 Hz bandwidth. The motor inertia is decoupled from the output, so the actuator is fast, torque-dense and backdrivable. — [IROS paper](https://ras.papercept.net/images/temp/IROS/files/2634.pdf); [Denis et al. ICRA 2019 (U. Laval)](https://robot.hbw01.fsg.ulaval.ca/fileadmin/documents/Events/ICRA2019/Papers/Denis-etal.pdf)
- **Upper-limb MR-clutch force-feedback exoskeleton (arXiv 2506.15124, 2025):** the clutch has a torque-to-mass ratio of 93.6 N·m/kg, 450 g, 42 N·m peak locking torque. — [arXiv](https://arxiv.org/abs/2506.15124)
- **Older MR clutch benchmarks:**
  - 75 N·m at 4.5 kg, about 17 N·m/kg.
  - Kikuchi compact clutch: 40 N·m at 2.2 kg, about 18 N·m/kg.
  - [Frontiers in Materials 2022 (HMR clutch)](https://frontiersin.org/articles/10.3389/fmats.2022.1039004/pdf)
- **Exonetik patents (assignee Exonetik Inc., Sherbrooke, QC):**
  - US12234900 B2 (2025-02-25) "Low-impedance actuation device using MR fluid clutch apparatuses": at least two MR actuator units working in antagonistic or collaborative mode. Family includes EP4100658B1 and WO2021155478.
  - EP3621560 "Exoskeleton, orthosis, wearable device or mobile robots using MR fluid clutch apparatus," citing WO2017031585. US12558239 appears as a US grant with this title.
  - US11267529 and US11878767 cover user-assist systems.
  - [USPTO Gazette US12234900](https://patentsgazette.uspto.gov/week08/OG/html/1531-4/US12234900-20250225.html); [EPO EP3621560](https://data.epo.org/gpi/EP3621560A4); [EPO EP4100658](https://data.epo.org/gpi/EP4100658A4); [USPTO PDF US12558239](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/12558239); [Justia Exonetik assignee list](https://patents.justia.com/assignee/exonetik-inc)
- **MR knee devices:**
  - JSME Robomec 2016: knee exo with an MR brake in a variable viscoelastic joint plus a clutch for backdrivability. — [J-STAGE](https://www.jstage.jst.go.jp/article/jsmermd/2016/0/2016_2A2-13b1/_article/-char/en)
  - Multifunctional motor/clutch/brake MR actuator for a knee brace. — [core.ac.uk](https://core.ac.uk/download/288373322.pdf)
- **Parker LORD:** sells MR devices, for example a 12 N·m "Tactile Feedback Device" MR brake, through distributors. — [Parker LORD TFD](https://phdevv9.parker.com/us/en/product/lord-12-nm-tactile-feedback-device-tfd/12-nm-tfd)
- **MR fluid background:** [Wikipedia: MR fluid](https://wikipedia.com/wiki/MR_fluid)

#### 8. Electrorheological (ER) brakes/actuators
- **US8142370 "Electro-rheological fluid brake and actuator devices and orthotic devices using the same":** controllable resistance, with or without active torque output, for knee or elbow orthoses. — [USPTO PDF](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/8142370); [Justia US20080097269](https://patents.justia.com/patent/20080097269)
- **AKROD active knee rehabilitation orthotic:** an ER fluid brake gives variable knee damping. — [Biologically Inspired Robotics ch.13 (O'Reilly)](https://www.oreilly.com/library/view/biologically-inspired-robotics/9781439854976/xhtml/ch13.xhtml); [PMC2217587](https://pmc.ncbi.nlm.nih.gov/articles/PMC2217587)
- **Older patent:** US5711746 "Portable controllable fluid rehabilitation devices." — [USPTO PDF](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/5711746)

#### 9. Solenoid clutches
- I found no exoskeleton-specific solenoid-clutch papers with measured performance in this session (see Gaps).

### Inferences

**Comparative summary for a DIY builder.** These are qualitative judgements from the cited findings plus general engineering knowledge; numbers are only those cited above.

| Type | Torque/force density | Bandwidth | Control power | Backdrivability/safety | DIY cost/printability | Best joints |
|---|---|---|---|---|---|---|
| SEA (printed or steel spring) | Moderate (spring adds mass/volume) | Low–moderate, limited by spring | Motor only | Good; spring absorbs shocks | Cheap. Housing, gears and cycloids printable; steel or printed spring | Elbow, knee, hip, ankle |
| VSA (MACCEPA/AwAS) | Lower (2 motors or extra mechanism) | Low for stiffness changes | 2nd motor | Good | Printable linkages; buy springs, bearings, 2nd motor | Ankle/knee research only |
| PEA / quasi-passive clutched spring | High effective, since the motor shrinks about 4–5× (Sarcos model) | Clutch-limited | Near zero (mechanical) to mW (electrostatic) | Clutch must release safely in swing | Ratchets, pawls, cams printable in PA-CF; buy springs | Ankle, knee, hip, back |
| Ratchet/pawl | High for locking | Discrete engage points | 0 W passive | Positive lock is a safety risk if it fails to release | Highly printable (PA-CF/PETG); steel pins | Ankle (Collins), back |
| Electrostatic/electroadhesive | Very light (26 g); 21–102 N/cm² | Fast (ms-scale typical; not sourced here) | mW (0.6 mW) | Slips when overloaded, which is intrinsically force-limited | Buy films (Al-BOPET, dielectric) and an HV supply; printed frame | Ankle, knee, back |
| MR clutch/actuator | 93.6 N·m/kg (clutch); torque/inertia about 150× | >70 Hz (Exonetik), 18–25 Hz | Continuous coil current, W-level | Excellent backdrivability; slips if overloaded | Buy MR fluid, seals, steel magnetic path; printed covers only | Elbow, knee, hip, shoulder |
| ER brake | Lower than MR | Fast | kV supply, low current | Brake-only, safe | Buy ER fluid | Knee/elbow rehab dampers |

- **MR clutches are not printable in their working parts.** The magnetic circuit must be ferromagnetic steel, and the fluid, seals and coil must be bought. On a Bambu printer you would print housings, coil bobbins (PA-CF/ABS) and covers.
- **Exonetik's portfolio (US12234900, EP3621560/US12558239, US11267529, US11878767) is recent and in force for personal-use reading.** Expiry is about 2037–2041 by the 20-years-from-filing rule (inference). A commercial clone would need FTO; personal use carries low practical risk.
- **CMU electrostatic clutch family:** earliest priority 2015-10-09 (PCT), so the patents should expire around 2035-10, subject to term adjustment and fees (inference).
- **Pratt/Williamson SEA US5650704 is expired.** The filing date was about 1995, so expiry was about 2015 (inference; Google lists "Expired – Lifetime"). SEA is free to use.
- **Sarcos US10821614/US11772283:** the 2017 filing (priority 2016 provisional) suggests expiry around 2037 if fees are maintained (inference). US10919161 has already lapsed for non-payment. Sarcos rebranded as Palladyne AI in 2024 (my background knowledge, not verified this session), which may affect maintenance of its hardware patent portfolio.

### Gaps
- The legal-status and expiration pages for these patents could not be fetched (patents.google.com blocked): US5650704, US10554154, US10821614, US11772283, US12234900. Expiry dates above are computed estimates.
- No MR fluid price was found; the MRF-132DG listing was not found. Parker LORD sells through distributors.
- SEA bandwidth numbers, the VSA-Cube torque/stiffness specs and ratchet or solenoid clutch performance data were not obtained.
- Electrostatic clutch engagement and release times were not obtained (the Diller paper full text was blocked).
- Electroadhesive failure modes (dielectric breakdown, humidity) and cycle life are hinted at by patent US12329218 ("extended life") but not quantified.

---

## Which of these are practical to 3D print, especially printed compliant springs in TPU or PA-CF?

### Takeaway
The structural, transmission and clutch-mechanism parts are very printable: SEA housings, planetary and cycloidal gearboxes, ratchets and pawls, levers, cams and coil bobbins. OpenSEA shows a working PLA-printed planetary SEA. Printed springs are viable for low-torque, research-grade SEAs:
- N20 spiral spring.
- OpenSEA stresses of 50–60 MPa sit in PLA's flexural range.

TPU is strongly viscoelastic, with hysteresis, stress-softening, residual strain and rate-dependent stiffness. That makes it a damper or bumper rather than a precise SEA spring. For about 20–100 N·m exo joints, buy steel torsion or compression springs (or machine a maraging/flexure spring) and print everything else.

### Cited Findings
- **OpenSEA** is fully 3D printed (PLA) with a torsional spring. FEA stresses of 50 and 60.2 MPa were judged within PLA's flexural range, and the design is adjustable for different joints and torque. — [Frontiers 2025](https://www.frontiersin.org/articles/10.3389/frobt.2025.1528266/full)
- **N20-SEA-module** uses a 3D-printed spiral torsion spring; torque is inferred from deflection. — [GitHub](https://github.com/jkugalde/N20-SEA-module/blob/main/README.md)
- **madhephaestus/SeriesElasticActuator** provides printable parts, recommended at 60% infill. — [GitHub](https://github.com/madhephaestus/SeriesElasticActuator)
- **FDM TPU flexible joints (PLOS ONE, Nov 2025):** characterised stiffness and damping under dynamic loading. Print density, layer thickness, raster angle and geometry all matter, and raster angle has the most influence on the spring coefficient. — [PMC12614568](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC12614568/); [RePEc](https://ideas.repec.org/a/plo/pone00/0336401.html)
- **Torsional stiffness of 3D-printed TPU compliant hinges:** measured experimentally and compared with theory (Baler et al.). — [dergipark](https://dergipark.org.tr/en/download/article-file/951101)
- **TPU under cyclic loading:** specimens showed non-linear behaviour with stress-softening and residual strain, and stiffness depends on loading rate. — [3D printed viscoelastic dampers patent US12710087](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/12710087)
- **Free-length drift:** in a TPU-printed soft actuator the free length had to be stabilised after one loading cycle because of viscoelasticity. — [arXiv 2211.10188](https://arxiv.org/pdf/2211.10188)
- **TPU mechanical properties and model parameters:** studied in Zhejiang University's journal (2023). — [zjujournals](https://www.zjujournals.com/gcsjxb/article/2023/1006-754X/1006-754X-2023-30-4-419/B038019F-7796-49b7-8B57-2D9C4F4DF532-F011.jpg.html)
- **Steel spring designs:**
  - Neurobionics open-source compact torsion-spring tool (custom designs in minutes). — [Neurobionics Lab](https://neurobionics.robotics.umich.edu/research/wearable-robotics/compact-spring-design)
  - MIT planar maraging-steel spring: at least 100 N·m, about 98 g. — [US20170241497A1](https://patents.google.com/patent/US20170241497A1/en); [MIT DSpace](https://dspace.mit.edu/handle/1721.1/103842)
- **Berkeley Humanoid Lite** chose cycloidal gearing because printed gearboxes are weaker than metal ones. This is relevant to printed SEA/PEA transmissions. — [arXiv 2504.17249](https://arxiv.org/pdf/2504.17249)
- **OpenMonopedal:** open-source 3D-printed cycloidal actuators plus passive elastic elements. — [ecosyste.ms entry](https://awesome.ecosyste.ms/projects/github.com%2Fadvrhumanoids%2Fopenmonopedal)

### Inferences

**Printable vs purchased by type (Bambu H3C multi-material):**
- **SEA:**
  - Print: housing and planetary/cycloid gears (PA-CF or PETG/ASA), spring carrier, encoder mounts.
  - Buy: motor, bearings, magnetic encoder, steel spring.
  - A PA-CF or PLA spiral or cross-flexure spring is acceptable for under about 5–10 N·m (elbow/wrist, research), with calibration and creep monitoring.
- **TPU:** use it for bumpers, end-stops, strap interfaces and intentional damping (a series viscoelastic element), not for force sensing, because of hysteresis and rate dependence.
- **PEA / quasi-passive:**
  - Print: ratchet wheel and pawl (PA-CF, ideally with steel pins or inserts at the contact), cams, levers, cable spools.
  - Buy: steel extension or torsion springs or latex/elastic bands (as in Collins-type designs), Bowden cables.
- **Electrostatic clutch:**
  - Print: frame, guides and housings.
  - Buy: Al-sputtered BOPET film, dielectric coating or film, and a small HV DC-DC converter (hundreds of volts at mW).
  - DIY construction is feasible but HV safety matters.
- **MR clutch:**
  - Print: only covers and bobbins.
  - Buy or machine: steel discs and housing, MR fluid, seals, coil wire.
  - Not practical as a printed device; buying an Exonetik or LORD unit is the realistic path.
- **VSA:** linkages are printable but the second motor and springs are bought, and the complexity is poor for DIY.
- **Material choice:** PA-CF is the best printable choice for stiff, creep-resistant structural and clutch parts. PLA has the best elastic modulus for printed flexure springs but creeps under sustained load and with heat. PETG/ASA sit in between.

### Gaps
- No peer-reviewed data was found on fatigue life or creep of FDM PA-CF or PLA torsion springs under exo-level cyclic loads (about 10⁶ gait cycles per year).
- No exoskeleton SEA using a TPU spring with measured torque accuracy was found.
- The OpenSEA spring material and stiffness (N·m/rad) were not visible in snippets; check the paper.
