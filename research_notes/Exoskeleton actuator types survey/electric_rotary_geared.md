# Electric Rotary Actuators for Exoskeleton Joints: QDD, Planetary, Cycloidal, Strain Wave, Compound/Wolfrom Planetary, 3D-Printed Gearboxes

Research-session note: web *search* worked, but direct page fetches failed for these hosts, which are outside this session's network allowlist: howtomechatronics.com, hackaday.com, locolab.robotics.umich.edu and arxiv.org. Most figures below come from search-result snippets of the cited pages and were not read in full context. Treat single-source numbers as provisional. Statements marked "(background knowledge, not verified this session)" are in the Inferences sections only.

## Q1. Which electric rotary architectures give the best torque density + backdrivability for exoskeleton joints?

### Takeaway
Quasi-direct drive (QDD) gives the best mix of backdrivability, bandwidth and impact tolerance for exoskeletons: a large-gap-radius BLDC motor with a single- or two-stage planetary, or a low-ratio cycloid, at roughly 6:1 to 10:1. Review literature favors it over harmonic-drive and series-elastic designs. Strain wave (harmonic) drives have the best compactness, ratio and precision, but poor efficiency and backdrivability. Cycloidal and planetary drives beat strain wave on efficiency and backdrivability at similar torque density. Higher-ratio planetary, compound and Wolfrom stages (20:1 to 30:1) are needed at the high-torque joints (ankle, hip) when only small motors fit, at a cost in backdrivability.

### Cited Findings

**Comparative / review evidence**
- A 2025 Sensors survey on high-torque-density joints for compliant lower-limb exoskeletons compares elastic actuation (harmonic-drive based) with non-elastic quasi-direct actuation. It argues QDD is more promising for exoskeletons because of its dynamic performance and light weight. — [Survey, Sensors 2025 (Nottingham Ningbo listing)](https://research.nottingham.edu.cn/en/publications/a-survey-on-design-and-control-methodologies-of-high-torque-densi/); [MDPI Sensors 25(13):4016](https://www.mdpi.com/1424-8220/25/13/4016)
- In a 2021 bench comparison (Actuators), a planetary-based actuator beat a harmonic-based actuator in all tests and was judged more suitable for hybrid exoskeletons. Harmonic drives are still favored where packaging and precision matter. — [par.nsf.gov 10292972](https://par.nsf.gov/servlets/purl/10292972) (search snippet; attribution to that PDF unconfirmed)
- A 2025 humanoid-actuation overview reports that cycloidal and planetary options beat strain wave drives in efficiency and backdrivability at comparable torque density, while strain wave keeps advantages in precision and compactness. — [Human-Level Actuation for Humanoids, arXiv 2511.06796](https://arxiv.org/pdf/2511.06796)
- The CYPLO flat cycloid-planetary series reducer paper (Sant'Anna) frames reducer choice for assistive exoskeletons as a balance between torque density, mechanical efficiency and backdrivability, often at the cost of size, complexity and cost. — [CYPLO, iris.sssup.it](https://www.iris.sssup.it/bitstream/11382/587777/1/Design_of_a_Novel_Flat_Cycloidal-Planetary_Series_Reducer_and_Experimental_Assessment_for_Assistive_Exoskeletons_Actuation-CYPLO.pdf)

**Fact sheet: BLDC quasi-direct drive (low-ratio planetary)**
- Principle: for a fixed mass budget and torque target, MIT's Biomimetics lab prefers a larger motor gap radius with a minimal gear ratio. Maximizing gap radius maximizes torque density, and a low ratio suits constant, bidirectional interaction with the environment. — [MIT Biomimetics, Optimal Actuator Design](https://biomimetics.mit.edu/research/1a9ba04b-d200-4743-b8fc-bf231f3231f0)
- The original design paper is Seok, Wensing, Wang, Otten, Lang & Kim, "Proprioceptive Actuator Design in the MIT Cheetah: Impact Mitigation and High-Bandwidth Physical Interaction for Dynamic Legged Robots," IEEE T-RO. Proprioceptive actuation uses collocated joint force control, with no torque sensor. — [MIT DSpace 1721.1/119863](https://dspace.mit.edu/handle/1721.1/119863); [PDF](https://fab.cba.mit.edu/classes/865.18/motion/papers/mit-cheetah-actuator.pdf)
- Cheetah 2 used a 5.8:1 ratio. Cheetah 3 used a single-stage 7.67:1 planetary with a custom high-torque-density motor. — [search summary of the Cheetah 3 paper, MIT DSpace](https://dspace.mit.edu/bitstream/1721.1/126619/2/IROS.pdf) (5.8 value not seen in the primary text)
- MIT Mini Cheetah actuator: 17 Nm peak torque, 250 W peak power, 40 rad/s top speed at 24 V, and maximum efficiency "just shy of 70%". It pairs a large surface-magnet BLDC with a planetary gear and integrated encoder and driver. — [Aalto blog summary of Katz's actuator](https://blogs.aalto.fi/jarivepsalainen/?p=134); thesis: [Katz, "A Low Cost Modular Actuator for Dynamic Robots" (MIT 2018)](https://dspace.mit.edu/bitstream/handle/1721.1/118671/1057343368-MIT.pdf)
- Mini Cheetah used 12 actuators whose motors were originally designed for drones. The robot weighs 9 kg, and its actuators are described as backdrivable, high-bandwidth, high force density and impact-robust. — [MIT News 2019](https://news.mit.edu/2019/mit-mini-cheetah-first-four-legged-robot-to-backflip-0304); [Katz et al. paper summary](https://bengravell.github.io/knowledge-base/papers/2019_katz_mini_cheetah_a_platform_for/)
- QDD exoskeleton results:
  - Zhu & Gregg (IEEE/ASME TMECH 2021) built a custom BLDC with encapsulated windings to improve its thermal environment and raise torque density. They note QDDs have low reflected inertia and friction, so low impedance and high backdrivability. — [ZhuGregg TMECH2021](https://locolab.robotics.umich.edu/documents/ZhuGregg-TMECH2021.pdf)
  - A QDD knee exoskeleton of 2.69 kg unilateral mass uses a 1.15 kg actuator giving 10.6 Nm nominal torque. — [PMC7971415](https://pmc.ncbi.nlm.nih.gov/articles/PMC7971415) (attribution from snippet)
  - Hu et al. (Dynamic Walking 2020): a QDD knee exoskeleton with a 6:1 transmission, 0.4 Nm backdrive torque and 40 Hz bandwidth. — [Dynamic Walking 2020 abstract](https://www.seas.upenn.edu/~posa/DynamicWalking2020/732-1107-1-RV.pdf)
  - QDD hip exoskeleton (arXiv 2004.00467) uses high-torque motors with low-ratio gearing for high bandwidth and backdrivability. — [arXiv 2004.00467](https://arxiv.org/pdf/2004.00467)
  - Squat-assist QDD soft knee exoskeleton. — [arXiv 1902.07106](https://arxiv.org/pdf/1902.07106)
- Commercial QDD units:
  - CubeMars AK80-9 V3.0 KV100: 9:1 ratio, 9 Nm rated, 22 Nm peak, 390 rpm rated, 490 g, about 45 Nm/kg peak (computed). — [openelab AK80-9 listing](https://openelab.io/fr/products/cubemars-ak80-9-actuator-motor)
  - mjbots qdd100 beta 3: 16 Nm peak for under 1 s; continuous 10 Nm for 60 s, 6 Nm for 400 s and 3.3 Nm indefinitely; beta 2 mass 475 g, about 34 Nm/kg peak. — [reach.dog qdd100 beta 3](https://reach.dog/shop/mjbots-robotic-systems/products/qdd100-beta-3); [mjbots blog](https://blog-575.pages.dev/tags/qdd100)
  - Unitree G1 knee (teardown via secondary source): two-stage planetary, 22.5:1, 120 Nm, about 1 kg actuator. — [humanoid.guide](https://humanoid.guide/?p=20748)

**Fact sheet: cycloidal and cycloid-QDD**
- A cycloidal QDD actuator for legged robots reports 82.3% efficiency, about 64 Nm/kg torque density and about 2 Nm static backdrive torque. Its comparison table lists BEAR at 47.7 Nm/kg, another unit at 83.7 Nm/kg, and one comparison unit at 90% efficiency. — [arXiv 2410.16591](https://arxiv.org/pdf/2410.16591)
- History: Lorenz Braren developed the cycloid gearbox (later the "Cyclo") in the 1920s and patented it in 1925. — [Wikiwand: Cycloidal drive](https://www.wikiwand.com/en/articles/Cycloidal_drive)

**Fact sheet: strain wave / harmonic drive**
- Musser's US 2,906,143 "Strain wave gearing" (United Shoe Machinery) was filed 21 March 1955 and issued 29 September 1959. It claims freedom from backlash and large torque capacity. — [Google Patents US2906143](https://patents.google.com/patent/US2906143); [Wikipedia: Strain wave gearing](https://www.Wikipedia.org/wiki/Harmonic_drive)
- ANYexo 2.0 (upper-limb exoskeleton) uses series-elastic actuators: 77 Nm peak at the shoulder SC/GH joints, 39 Nm at the elbow and 23 Nm at the wrist. — [ANYexo Full, ETH](https://research-collection.ethz.ch/bitstream/handle/20.500.11850/584411/ANYexo_Full.pdf?sequence=1)

**Fact sheet: compound / Wolfrom (3K) planetary**
- COMPAct (arXiv 2510.07197, 2025) is an optimizer with automated CAD for 3D-printed planetary actuators. It covers four types: single-stage, compound, Wolfrom (3K) and double-stage. Measured mechanical efficiency was 60–80% for single-stage and about 60% for compound. It also measured backlash and stiffness. — [COMPAct arXiv](https://arxiv.org/html/2510.07197v1)
- Sant'Anna (MD-25-1816) evaluated two 3D-printed 1:30 compound planetary reducers for exoskeleton actuation. One used standard bearings and one used printed bearing races with steel rollers. — [iris.santannapisa.it](https://www.iris.santannapisa.it/retrieve/c966b2af-40d9-4f00-ae12-674c9b95831b/md-25-1816.pdf)
- A hobbyist split-ring compound planetary reaches 171.5:1 and was torque-tested with hanging weights. — [Hackster](https://www.hackster.io/news/this-split-ring-compound-planetary-gear-system-can-achieve-super-high-reductions-4f2c4e103a22)

**Joint torque requirements (biomechanics)**
- Level walking, peak moments:
  - Ankle plantarflexion: about 0.95–1.09 Nm/kg.
  - Knee extension: about 0.53–0.58 Nm/kg.
  - Knee flexion: about 0.33–0.37 Nm/kg.
  - Hip extension: about 0.32–0.34 Nm/kg.
  - Hip abduction: about 0.55–0.59 Nm/kg.
  - Source: [PMC5890221 Table 1](https://pmc.ncbi.nlm.nih.gov/articles/PMC5890221/table/tbl_001)
- Stair ascent and descent, peak extensor moments: hip about 1.1 Nm/kg, knee about 0.9 Nm/kg, ankle about 0.7–0.8 Nm/kg. — [PMC3460801 Table 3](https://pmc.ncbi.nlm.nih.gov/articles/PMC3460801/table/T3)
- An 80 kg person walking at a cadence near Winter's 0.925 Hz needs maximum torques of about 140 Nm at the ankle, 40 Nm at the knee and 40–80 Nm at the hip. — [JNER 8:22 Table 3](https://jneuroengrehab.biomedcentral.com/articles/10.1186/1743-0003-8-22/tables/3)
- Upper limb:
  - One cable exosuit design target, for the 5th–95th percentile population: shoulder 4–6 Nm, elbow 3–5 Nm assist. Worst-case gravity torques are 7.8 Nm at the shoulder and 2.6 Nm at the elbow. — [Cambridge core-reader article](https://www.cambridge.org/core/product/14D2CC4826BE54DFD9005D0425E8EAC3/core-reader)
  - A rehab exoskeleton simulation found about 30 Nm needed at the shoulder (flexion/extension and abduction/adduction) and about 10 Nm at the elbow. — [PMC11265997](https://pmc.ncbi.nlm.nih.gov/articles/PMC11265997) (attribution from snippet)

### Inferences
- **Fit by joint (80 kg user, partial assist assumed):**
  - **Knee (about 40 Nm walking peak):** a single AK80-9 or qdd100-class QDD (16–22 Nm peak) covers partial assist. Full walking torque needs about 2–3x that, from a larger motor, a two-stage 15–25:1 planetary or a QDD-cycloid.
  - **Hip (40–80 Nm peak):** same approach as the knee, with more torque.
  - **Ankle (about 140 Nm, most demanding):** usually needs higher ratios (20–50:1), a cable or belt to a proximal motor, or a cycloid or compound stage. Full QDD backdrivability is hard to keep at that torque.
  - **Elbow and shoulder (about 3–30 Nm):** well within QDD range. Here backdrivability and safety dominate, so QDD or low-ratio cycloid is a good fit.
- **Torque density bands** (computed from the figures above):
  - QDD planetary: about 30–50 Nm/kg (AK80-9 about 45, qdd100 about 34).
  - Cycloid-QDD research units: 48–84 Nm/kg.
  - Two-stage planetary humanoid joints: about 120 Nm/kg (Unitree G1 knee).
- **Strain wave drives (background knowledge, not verified this session):**
  - Efficiency is typically 60–85%, ratios 30:1 to 160:1, with near-zero backlash.
  - They are poorly backdrivable at high ratios, so exoskeletons using them typically add a torque sensor or series elastic element.
  - This fits Ekso/ReWalk-style rehab devices but not transparent-assist devices.
- **Mini Cheetah actuator** (background knowledge from Katz's thesis, not verified this session): 6:1 single-stage planetary, about 480 g, built on a modified T-motor / drone-class outrunner.

### Gaps
- Could not read Zhu & Gregg TMECH 2021 in full. Its exact backdrive torque, peak/continuous torque and Nm/kg are missing.
- Mini Cheetah gear ratio and mass were not confirmed from the primary text this session.
- No consistent cross-architecture dataset under identical test conditions was found. Nm/kg figures come from different papers and conditions.
- No cost data for commercial harmonic drives (e.g. HD CSF series) or cycloidal reducers was gathered.

## Q2. How well do 3D-printed versions perform in practice, and with which materials?

### Takeaway
Printed gearboxes work for prototyping and low-duty assist. Reported failure or sustained torques are about 3–17 Nm, versus the 40–140 Nm that full lower-limb assistance needs. Heat-driven creep and fatigue are the dominant failure modes. PETG (and PA/PA-CF for rigid parts) is preferred over PLA for parts that flex or run warm. All bearings, shafts, magnets and motors are bought. The common hybrid uses printed rings, discs and carriers with steel pins, rollers or dowels to raise torque and life.

### Cited Findings
- **Printed cycloidal**
  - A personal 3D-printed cycloidal quadruped actuator held over 12 Nm in a static test. It finally failed because the motor controller could not supply enough current, not because the printed parts broke. Dynamic performance was weaker, which the author put down to controller tuning. — [scferro.github.io](https://scferro.github.io/projects/03-actuator)
  - A PA12 carbon-fiber cycloidal disc failed after 10⁵ cycles in a run-to-failure test, with damage near the bearing rather than the teeth. The cause was fatigue accelerated by heat. At 70 °C and 90 °C, 0.2 mm plastic deformation was reached after 30,000 and 5,000 cycles respectively. — [MDPI Appl. Sci. 16(6):2866](https://www.mdpi.com/2076-3417/16/6/2866)
  - Other maker results: a Hackster cycloidal gearbox gave about 1.67 Nm at 15:1, and a MakerWorld design measured 3.43 Nm output. — [Hackster](https://www.hackster.io/sci123/3d-printed-cycloidal-gear-box-4276f7); [MakerWorld 2488882](https://www.makerworld.com/en/models/2488882)
  - Aaed Musa built a 3D-printed cycloidal gearbox that sits inside a BLDC stator. Hackaday's write-up mentions testing in the video but gives no figures in its text, and notes planned upgrades to metal parts. — [Hackaday 2024-02-16](https://hackaday.com/2024/02/16/compact-cycloidal-drive-lives-inside-this-custom-brushless-motor)
  - A further 2026 cycloidal test write-up exists but could not be fetched. — [Hackaday 2026-08-01](https://hackaday.com/2026/08/01/testing-a-3d-printed-cycloidal-gearbox-design/)
  - OpenCycloid chose cycloidal gearing after its planetary trials failed to meet its needs. — [Instructables: OpenCycloid](https://www.instructables.com/OpenCycloid-3D-printed-Open-Source-Robotic-Actuato)
- **Printed strain wave**
  - A PLA harmonic drive was reported to repeatedly produce 10 Nm output torque. — [Hackaday 2021-05-24](https://hackaday.com/2021/05/24/a-high-torque-3d-printed-harmonic-drive)
  - The Robrotics HD20 printable strain wave gearbox was tested at 3.3 Nm and recommends PETG for the flexspline. The nylon variant was withdrawn as "not performing well enough". It warns that PLA "has almost no fatigue life in that duty and will crack". — [github.com/robrotics/hd20](https://github.com/robrotics/hd20/releases)
  - A PETG 1:60 harmonic drive was built for destructive testing. Backlash lessons from it: a toothed rubber belt flexspline was too flexible and added backlash, and triangular teeth leave residual backlash, so trapezoidal profiles were suggested. — [hackaday.io 120377](https://hackaday.io/project/120377-3d-printed-strain-wave-gear); [first iteration log](https://hackaday.io/project/120377-3d-printed-strain-wave-gear/log/142472-flashback-to-my-first-iteration); [compact strain wave actuators](https://hackaday.io/project/165599-compact-strain-wave-gear-actuators); [Open HD](https://hackaday.io/project/160378-open-hd)
  - A patent on plastic strain wave components describes fatigue testing over 10,000 cycles and maximum breaking torque tests. A separate USPTO filing covers making flexsplines by metal additive manufacturing. — [USPTO 12460710](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/12460710); [USPTO 11198181](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/11198181)
  - HowToMechatronics ran a head-to-head printed harmonic-vs-cycloidal test of torque, backlash and wear. The page could not be fetched, so no numbers are available. — [HowToMechatronics](https://howtomechatronics.com/how-it-works/harmonic-vs-cycloidal-drive-designing-3d-printing-testing)
- **Printed planetary / QDD**
  - OpenTorque (Gabrael Levine) is a 3D-printed QDD planetary actuator.
    - Print settings: 50% infill, at least 1.2 mm walls, support-free parts, M3 heat-set inserts.
    - Hardware: a 9235-100KV Multistar motor, ODrive control and a frameless fan.
    - v2 replaced two thin-section bearings with one crossed-roller bearing, added a direct-drive variant and is used in the Blackbird biped.
    - One builder used a Taulman Alloy 910 (nylon) printed helical gear with a VESC 100A. No independent benchmarks were found.
    - Sources: [hackaday.io 159404](https://HackaDay.io/project/159404-opentorque-actuator); [v2 log](https://hackaday.io/project/159404/log/156019-opentorque-v2); [instructions](https://hackaday.io/project/159404/instructions); [RobotShop forum](https://community.robotshop.com/forum/t/3d-printed-opentorque-actuator)
  - Other printed BLDC servos:
    - A hackaday.io "3D printed BLDC servo with 30 Nm torque" (title claim), released with an open-source driver. — [hackaday.io 189339](https://HackaDay.io/project/189339-3d-printed-bldc-servo-with-30nm-torque-60)
    - Romulus M2 BLDC Actuator. — [Instructables](https://www.instructables.com/Romulus-M2-BLDC-Actuator)
    - TipTapMotor, a modular printed BLDC actuator with an 8:1 planetary. — [GitHub DarrenLevine/TipTapMotor](https://github.com/DarrenLevine/TipTapMotor)
    - OpenQDD, a 9:1 planetary. — [hackaday.io TOPS log](https://hackaday.io/project/192122-tops/log/221565-qdd-actuators)
  - COMPAct (2025) prints single-stage, compound, Wolfrom and double-stage planetary actuators straight from its CAD generator. Single-stage reached 60–80% efficiency and compound about 60%. — [COMPAct arXiv 2510.07197](https://arxiv.org/html/2510.07197v1)
  - A Sant'Anna 1:30 printed compound planetary for exoskeletons compared standard bearings with printed races plus steel rollers. — [md-25-1816](https://www.iris.santannapisa.it/retrieve/c966b2af-40d9-4f00-ae12-674c9b95831b/md-25-1816.pdf)
  - A University of Southern Queensland dissertation 3D-printed several Archimedes-drive prototypes (a steel-roller friction reduction drive) and measured backlash and torque. — [Gooneratne dissertation](https://sear.unisq.edu.au/51812/2/GOONERATNE%20Shaun%20dissertation_redacted.pdf)
  - A U. Twente MSc thesis on printed actuators/gearboxes. — [Volbeda MA thesis](https://essay.utwente.nl/fileshare/file/103595/103595_Volbeda_MA_EEMCS.pdf)

### Inferences
- **Materials for the Bambu H3C** (based on the failure modes above):
  - **Flexspline:** PETG or TPU-hybrid. Avoid PLA.
  - **Ring gears, cycloid discs, carriers:** PA-CF or ASA/ABS for heat resistance, since creep at 70–90 °C is the cited failure mode.
  - **Housings:** PLA or PETG are acceptable, with their glass transition kept in mind near the motor.
- **What must be bought:**
  - BLDC motor (magnets, stator).
  - Deep-groove and crossed-roller or thin-section bearings.
  - Steel dowel pins for cycloid rollers and planet shafts.
  - Magnetic encoder (AS5047/AS5600/MA730).
  - Driver.
  - Fasteners and heat-set inserts.
- **Wear and backlash:** printed gears develop backlash as teeth wear. Cycloid designs with steel rollers and printed discs hold up better than all-plastic involute gears.
- **Use case:** a printed knee or elbow actuator in the 10–15 Nm class is realistic for light assistance and prototyping. For anything load-bearing at the hip or ankle, printed parts should be treated as prototypes before machining in aluminium or steel.

### Gaps
- Could not retrieve Aaed Musa's measured torque and backlash numbers, the HowToMechatronics comparison results, or the Hackaday 2026 cycloidal test (hosts blocked).
- No Skyentific-specific measured data was found.
- No peer-reviewed long-term wear study of printed planetary gears under exoskeleton-like duty cycles was found.

## Q3. What motors and drivers do open-source builders use?

### Takeaway
Builders mostly use large-diameter, low-KV pancake outrunners from drones and gimbals (Mini Cheetah-style T-motor derivatives, 8108/8308-class, 9235 Multistar) or integrated QDD modules (CubeMars AK series, mjbots qdd100, RobStride). Drivers are ODrive, moteus, VESC, CubeMars' own CAN controller, or SimpleFOC for small gimbal motors. Exoskeleton research platforms such as OpenExo (NAU) use CubeMars AK80-9.

### Cited Findings
- **OpenExo (NAU):** an open-source exoskeleton published in Science Robotics (2025) that releases software, electronics and control. It chose the CubeMars AK80-9 V3.0 KV100 after extensive evaluation. — [OpenExo site](https://theopenexo.nau.edu/); [CubeMars note](https://www.cubemars.com/openexo-open-source-exoskeleton-powered-by-cubemars-ak-motor.html)
- **Georgia Tech AI exoskeletons:** reported to use AK80-9 KV100 (vendor claim). — [CubeMars](https://www.cubemars.com/robotic-actuator-powering-georgia-tech-is-ai-exoskeletons.html)
- **NAU capstone exoskeleton actuator:** notes the AK controller firmware is open source and drivable over CAN. — [NAU memo](https://sce.nau.edu/capstone/projects/ME/2021/20F09_ExoskeletonActuator/Documents/Implementation%20memo.pdf)
- **AK80-9 specs:** 9 Nm rated, 22 Nm peak, 490 g, 9:1. It is marked EOL at one retailer. — [openelab](https://openelab.io/fr/products/cubemars-ak80-9-actuator-motor)
- **mjbots qdd100 beta 3:** 16 Nm peak and 3.3 Nm indefinite continuous. The moteus r4.3 controller uses an STM32G4 at 170 MHz with 60 A peak phase current. — [reach.dog](https://reach.dog/shop/mjbots-robotic-systems/products/qdd100-beta-3); [mjbots blog](https://blog-575.pages.dev/tags/servo); [ground-truth torque test](https://blog-575.pages.dev/2020/03/25/ground-truth-torque-testing-for-qdd100)
- **RobStride00:** a compact QDD with 14 Nm peak. — [openelab guide](https://openelab.io/blogs/learn/what-is-robstride00-compact-14nm-qdd-robot-joint-motor)
- **OpenTorque:** 9235-100KV Multistar motor with ODrive; another builder used a VESC 100A. — [hackaday.io 159404](https://hackaday.io/project/159404/instructions); [RobotShop forum](https://community.robotshop.com/forum/t/3d-printed-opentorque-actuator)
- **Mini Cheetah:** used drone-derived motors. — [MIT News](https://news.mit.edu/2019/mit-mini-cheetah-first-four-legged-robot-to-backflip-0304)
- **MAD 1005 EEE (90 KV):** about 3.9 Nm maximum motor torque, as an example of drone-motor torque before any reduction. — [rcdrone.top](https://rcdrone.top/products/src-mad-849-mad-1005-eee-drone-motor)
- **Other vendors:** CubeMars sells a QDD line for humanoids and quadrupeds; DeepRobotics sells J80/J100 joints. — [CubeMars QDD](https://www.cubemars.com/qdd-motors-for-humanoid-and-quadruped-robots.html); [DeepRobotics J80/J100](https://deeprobotics.cn/en/wap/j80j100.html)

### Inferences
- A DIY QDD gives about 15–25 Nm from an 8308/8108/9235-class motor at 6–9:1. Approximate DIY BOM cost, a rough estimate not sourced this session:
  - Motor: about $60–150.
  - Bearings, pins, encoder: about $20–40.
  - Driver: about $50–200 (ODrive S1 / moteus / VESC clone).
  - Total: about $150–400, versus commercial AK80-9 / qdd100 units that sold in roughly the $400–700 range.

### Gaps
- No sourced specs this session for Eaglepower 8308, MAD M6C12 or T-motor (the searches returned no relevant pages).
- No current 2026 prices or details on moteus r4.11/n1, SimpleFOC compatibility, or ODrive S1/Pro.

## Q4. What are the key patents, and are they expired?

### Takeaway
The foundational patents for all the core mechanisms have long expired: Musser's strain wave (1959 grant), Braren's cycloid (1920s–1930s), and planetary and Wolfrom gearing (19th–early 20th century). Active patents are on specific implementations, for example Unitree's 2025 US grants on integrated joint units and overload-resistant planetary reducers. For personal non-commercial use, the basic architectures are free to build.

### Cited Findings
- **US 2,906,143, "Strain wave gearing"** (C.W. Musser / United Shoe Machinery): filed 21 March 1955, issued 29 September 1959. Related patents in the family, e.g. US2943513 "Dual strain wave gearing" and US2930254 "Harmonic gearing with extended contact", are listed as "Expired - Lifetime". — [US2906143](https://patents.google.com/patent/US2906143); [US2943513](https://patents.google.com/patent/US2943513); [US2930254](https://patents.google.com/patent/US2930254)
- Wikipedia dates the concept to a 1957 Musser patent, which conflicts with the 1959 issue date. This is likely a filing/publication versus grant distinction. — [Wikipedia](https://www.Wikipedia.org/wiki/Harmonic_drive)
- Other expired strain-wave implementation patents: US4663813 (internal wave generator manufacture) and US3789700 (roller planetary wave generator). — [US4663813](https://patents.google.com/patent/US4663813); [US3789700A](https://patents.google.com/patent/US3789700A/enExample)
- **Cycloid:**
  - Lorenz Braren's 1925 patent; his US counterpart is likely US1867492A "Gear transmission" (inventor Lorenz Konrad Braren).
  - Later German patents: DE859552C and DE856086C. Assignee "Cyclo-Getriebebau Lorenz Braren GmbH".
  - Sumitomo Heavy Industries holds later internal-meshing planetary (cycloid) patents, e.g. a 1991 US patent.
  - Note: US1694031, sometimes cited, is a motion-picture camera patent, not a cycloid patent.
  - Sources: [Wikiwand](https://www.wikiwand.com/en/articles/Cycloidal_drive); [US1867492A](https://patents.google.com/patent/US1867492A); [DE3206992A1 Zykloidengetriebe](https://patents.google.com/patent/DE3206992A1/en%01rdf_load_stackoverflow); [US4050331A Cycloidal gears](https://patents.google.com/patent/US4050331A/esLanguage)
- **Unitree (Hangzhou Yushu Technology Co., Ltd.):**
  - US 12,240,103 B2 (granted 4 March 2025; inventors Xingxing Wang, Zhiyu Yang): an integrated joint unit with two stacked motor-plus-planetary-reducer assemblies.
  - US 12,228,201 B2 (18 February 2025): "Overload impact-resistant planetary reducer, robot joint, and quadruped robot", which uses a buffer layer with deformation holes in the gear teeth.
  - Sources: [USPTO OG US12240103](https://patentsgazette.uspto.gov/week09/OG/html/1532-1/US12240103-20250304.html); [USPTO OG US12228201](https://patentsgazette.uspto.gov/week07/OG/html/1531-3/US12228201-20250218.html); [Justia assignee list](https://patents.justia.com/assignee/hangzhou-yushu-technology-co-ltd)
- **Other active filings:**
  - US12401254B1, "Stiffness-variable joint actuator with motor-reducer integration" (cites Mini Cheetah). — [Google Patents](https://patents.google.com/patent/US12401254)
  - Plastic strain wave components. — [USPTO 12460710](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/12460710)
  - Metal-AM flexsplines (likely Caltech/JPL). — [USPTO 11198181](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/11198181)

### Inferences
- Under pre-1995 US rules, 17-year terms from grant mean the Musser patents lapsed around 1976–77 and Braren's 1930s US patent long before that (background knowledge).
- The Nabtesco RV (two-stage planetary plus cycloid) patents date from the 1980s and are also expired (background knowledge, not verified this session).
- Wolfrom gearing dates to Ulrich Wolfrom, 1912, and is public domain (background knowledge, not verified).
- For DIY personal use the patent risk is negligible. Recent patents (Unitree 2025, plastic strain wave, AM flexsplines) cover specific features and matter only for commercialization.

### Gaps
- No MIT, Sangbae Kim or Ben Katz patent on proprioceptive or QDD actuators was found this session. The QDD concept appears to be published openly rather than patented, but this is unconfirmed.
- Nabtesco RV patent numbers and Sumitomo Cyclo patent numbers and statuses were not retrieved.
- The legal status of US12460710 and US11198181 (assignees, expiry) was not verified.
