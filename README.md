<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./assets/header-dark.svg" />
  <source media="(prefers-color-scheme: light)" srcset="./assets/header-light.svg" />
  <img alt="Md. Anas Ahmad Nirob — ECE Undergraduate & Aspiring RTL / VLSI Engineer at KUET" src="./assets/header-dark.svg" width="100%" />
</picture>

<br />

[![Verilog Library](https://img.shields.io/badge/Verilog_HDL-48_Pairs_%7C_96_.v_Files-B45309?style=flat-square&logo=github&logoColor=white)](https://github.com/AnasAhmadNirob/Verilog-HDL-Initial-Stage)
[![LinkedIn](https://img.shields.io/badge/LinkedIn-Connect-0A66C2?style=flat-square&logo=linkedin&logoColor=white)](https://www.linkedin.com/in/anasahmadnirob/)
[![Email](https://img.shields.io/badge/Email-anasahmadnirob21%40gmail.com-334155?style=flat-square&logo=gmail&logoColor=white)](mailto:anasahmadnirob21@gmail.com)

</div>

---

## Profile Datasheet

Undergraduate **Electronics and Communication Engineering (ECE)** student at **Khulna University of Engineering & Technology (KUET)**, Bangladesh — building from digital logic and Verilog RTL fundamentals toward **VLSI design, digital IC engineering, and semiconductor technology**. I also contribute to **NeoLearnia**, an educational entrepreneurship initiative focused on making structured technical learning more accessible.

| Specification | Detail |
| :--- | :--- |
| **Institution** | Khulna University of Engineering & Technology (KUET), Khulna, Bangladesh |
| **Degree & Stage** | B.Sc. in Electronics and Communication Engineering (ECE) · 2nd Year, 2nd Term (`2.2`) · 2025–Present |
| **Primary Direction** | RTL Design · Verilog HDL · Digital IC / VLSI · Semiconductor Devices · Embedded Systems |
| **Verification Flow** | Icarus Verilog (`iverilog` / `vvp`) · GTKWave (`.vcd` waveform analysis) · Robei EDA · Proteus |
| **Proof of Work** | **48** Verilog design + testbench pairs (**96** `.v` files) · **6** FSMs with state diagrams & waveforms · **3** documented hardware builds |
| **Credentials** | **3** Technical Verilog HDL certificates *(Maven Silicon, EDA Academy)* · **2** Professional Dev. *(CQPS)* |
| **Beyond Academics** | **NeoLearnia** — digital learning initiatives, teaching, content development, finance & team collaboration |
| **Open To** | Undergraduate research collaboration, hardware/RTL internships, VLSI mentorship, and EdTech projects |

---

## Verilog HDL Portfolio — Bird's-Eye View

[**`Verilog-HDL-Initial-Stage`**](https://github.com/AnasAhmadNirob/Verilog-HDL-Initial-Stage) is my structured RTL learning repository (`MIT License`). Every module ships as a **paired design and directed testbench** (`48` pairs, `96` `.v` files across `29` top-level directories), simulated with **Icarus Verilog** and inspected via **`$dumpvars` / GTKWave** waveforms.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./assets/verilog-map-dark.svg" />
  <source media="(prefers-color-scheme: light)" srcset="./assets/verilog-map-light.svg" />
  <img alt="Architecture coverage map of 48 Verilog HDL design and testbench pairs across 6 categories" src="./assets/verilog-map-dark.svg" width="100%" />
</picture>

### RTL Engineering Highlights & Verified FSMs

Across my sequential and control modules, designs follow **clean two-`always`-block FSM partitioning** — `localparam` state encoding, asynchronous reset with non-blocking (`<=`) state updates, combinational `always @(*)` next-state decoding with blocking (`=`) assignments and `default` safety, and continuous output assignments distinguishing Moore vs. Mealy behavior.

| Module | Type | Artifact Links |
| :--- | :--- | :--- |
| **`101` Sequence Detector** | Mealy FSM · `rst_n` | [RTL](https://github.com/AnasAhmadNirob/Verilog-HDL-Initial-Stage/blob/main/101%20Detector%20Mealy/Code/design.v) · [TB](https://github.com/AnasAhmadNirob/Verilog-HDL-Initial-Stage/blob/main/101%20Detector%20Mealy/Code/test.v) · [State Diagram](https://github.com/AnasAhmadNirob/Verilog-HDL-Initial-Stage/blob/main/101%20Detector%20Mealy/State%20Diagram/Screenshot%202026-12-24%20162055.png) · [Waveform](https://github.com/AnasAhmadNirob/Verilog-HDL-Initial-Stage/blob/main/101%20Detector%20Mealy/Wave%20Shape/Screenshot%202026-12-24%20161951.png) |
| **`101` Sequence Detector** | Moore FSM · Overlapping | [RTL](https://github.com/AnasAhmadNirob/Verilog-HDL-Initial-Stage/blob/main/Moor%20Sequence%20Detector%20101%20%28Overlapping%29/Code/design.v) · [TB](https://github.com/AnasAhmadNirob/Verilog-HDL-Initial-Stage/blob/main/Moor%20Sequence%20Detector%20101%20%28Overlapping%29/Code/test.v) · [State Diagram](https://github.com/AnasAhmadNirob/Verilog-HDL-Initial-Stage/blob/main/Moor%20Sequence%20Detector%20101%20%28Overlapping%29/State%20Diagram/Screenshot%202026-12-24%20011425.png) · [Waveform](https://github.com/AnasAhmadNirob/Verilog-HDL-Initial-Stage/blob/main/Moor%20Sequence%20Detector%20101%20%28Overlapping%29/Wave%20Shape/Screenshot%202026-12-24%20011310.png) |
| **`1011` Sequence Detector** | Moore FSM | [RTL](https://github.com/AnasAhmadNirob/Verilog-HDL-Initial-Stage/blob/main/1011%20Moore%20detector%20%28Non%20overlapping%29/Code/design.v) · [TB](https://github.com/AnasAhmadNirob/Verilog-HDL-Initial-Stage/blob/main/1011%20Moore%20detector%20%28Non%20overlapping%29/Code/test.v) · [State Diagram](https://github.com/AnasAhmadNirob/Verilog-HDL-Initial-Stage/blob/main/1011%20Moore%20detector%20%28Non%20overlapping%29/State%20Diagram/Designer.png) · [Waveform](https://github.com/AnasAhmadNirob/Verilog-HDL-Initial-Stage/blob/main/1011%20Moore%20detector%20%28Non%20overlapping%29/Wave%20Shape/Screenshot%202026-12-24%20164852.png) |
| **Rising Edge Detector** | Mealy FSM · `Low`/`High` | [RTL](https://github.com/AnasAhmadNirob/Verilog-HDL-Initial-Stage/blob/main/Rising%20Edge%20Detector/Code/design.v) · [TB](https://github.com/AnasAhmadNirob/Verilog-HDL-Initial-Stage/blob/main/Rising%20Edge%20Detector/Code/test.v) · [State Diagram](https://github.com/AnasAhmadNirob/Verilog-HDL-Initial-Stage/blob/main/Rising%20Edge%20Detector/State%20Diagram/Screenshot%202026-12-24%20191636.png) · [Waveform](https://github.com/AnasAhmadNirob/Verilog-HDL-Initial-Stage/blob/main/Rising%20Edge%20Detector/Wave%20Shape/Screenshot%202026-12-24%20192217.png) |
| **Traffic Light Controller** | Moore FSM · `G`/`Y`/`R` | [RTL](https://github.com/AnasAhmadNirob/Verilog-HDL-Initial-Stage/blob/main/Traffic%20Light/Code/design.v) · [TB](https://github.com/AnasAhmadNirob/Verilog-HDL-Initial-Stage/blob/main/Traffic%20Light/Code/test.v) · [State Diagram](https://github.com/AnasAhmadNirob/Verilog-HDL-Initial-Stage/blob/main/Traffic%20Light/State%20Diagram/Screenshot%202026-12-23%20234936.png) · [Waveform](https://github.com/AnasAhmadNirob/Verilog-HDL-Initial-Stage/blob/main/Traffic%20Light/Wave%20Shape/Screenshot%202026-12-23%20234814.png) |
| **Toggle FSM** | Moore FSM · `OFF`/`ON` | [RTL](https://github.com/AnasAhmadNirob/Verilog-HDL-Initial-Stage/blob/main/Toggle%20FSM/Code/design.v) · [TB](https://github.com/AnasAhmadNirob/Verilog-HDL-Initial-Stage/blob/main/Toggle%20FSM/Code/test.v) · [State Diagram](https://github.com/AnasAhmadNirob/Verilog-HDL-Initial-Stage/blob/main/Toggle%20FSM/State%20Diagram/Screenshot%202026-12-23%20223603.png) · [Waveform](https://github.com/AnasAhmadNirob/Verilog-HDL-Initial-Stage/blob/main/Toggle%20FSM/Wave%20Shape/Screenshot%202026-12-23%20231141.png) |

**Other Notable RTL Blocks:** [`8-bit ALU` (8 ops, carry & zero flags)](https://github.com/AnasAhmadNirob/Verilog-HDL-Initial-Stage/tree/main/8Bit%20ALU) · [`4-bit Carry Look-Ahead Adder`](https://github.com/AnasAhmadNirob/Verilog-HDL-Initial-Stage/tree/main/CLA%20Logic) · [`8-bit Universal Shift Register`](https://github.com/AnasAhmadNirob/Verilog-HDL-Initial-Stage/tree/main/Universal%20Shift%20Register%208bit) · [`8-bit LFSR`](https://github.com/AnasAhmadNirob/Verilog-HDL-Initial-Stage/tree/main/8bit%20LFSR) *(primitive poly x⁸+x⁶+x⁵+x⁴+1)* · [`8-bit Barrel Shifters (L/R)`](https://github.com/AnasAhmadNirob/Verilog-HDL-Initial-Stage/tree/main/Barrel%20Shifter%208%20bit) · [`Mod-N Counter`](https://github.com/AnasAhmadNirob/Verilog-HDL-Initial-Stage/tree/main/Mod_N%20Counter) · [`BCD Adder`](https://github.com/AnasAhmadNirob/Verilog-HDL-Initial-Stage/tree/main/BCD%20adder) · [`BCD to 7-Segment`](https://github.com/AnasAhmadNirob/Verilog-HDL-Initial-Stage/tree/main/BCD%20to%20SEVEN%20Seg)

---

## Selected Hardware & Software Projects

| Project | Domain | Summary | Reference |
| :--- | :--- | :--- | :--- |
| **6-bit Counter-Type ADC** | Mixed-Signal Hardware | Digital-ramp ADC pairing a comparator, clock-gating AND gate, 6-bit binary counter, and 6-bit DAC feedback loop (64 levels). | Hardware Design |
| **4-bit Access Control System** | Digital Hardware | Equality-based verification circuit (`XNOR` / `AND` logic ICs) comparing a 4-bit user code against a preset key for Grant/Deny output. | Hardware Design |
| **Optical Pulse Detector (LM741)** | Analog Electronics | Minimal analog front-end detecting optical pulse variations via sensor biasing, RC coupling, and single op-amp conditioning. | Hardware Design |
| **Snake Water Gun (`CSE-1210`)** | C Programming | Modular console game implementing structs, pointers, RNG, ASCII interface, and persistent score history via file I/O. | [Repo](https://github.com/AnasAhmadNirob/Snake_Water_Gun) |
| **BankingSystem** | C Programming | Console ATM simulation practicing branching, menu loops, balance management, and credential verification. | [Repo](https://github.com/AnasAhmadNirob/BankingSystem) |

---

## Engineering Trajectory

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./assets/roadmap-dark.svg" />
  <source media="(prefers-color-scheme: light)" srcset="./assets/roadmap-light.svg" />
  <img alt="Four-stage engineering trajectory from digital logic and Verilog HDL to SystemVerilog/FPGA and VLSI/ASIC research" src="./assets/roadmap-dark.svg" width="100%" />
</picture>

---

## Credentials, Labs & Technical Stack

### Verified Credentials

| Track | Certificate | Issuer | Date | Verification |
| :--- | :--- | :--- | :--- | :--- |
| **Technical** | Verilog HDL — Hands On | Maven Silicon | Dec 2026 | `MSUID: 9921107095` |
| **Technical** | Verilog Coding — Fundamentals | EDA Academy | Dec 2026 | [Verify ↗](https://www.edaacademy.com/certificates/a45b93e4-1d8f-4dac-8e19-c4da5a8b81c7) |
| **Technical** | Learning Verilog Language Based on Robei EDA | EDA Academy | Dec 2026 | [Verify ↗](https://www.edaacademy.com/certificates/6516c695-31d0-4ab0-88a7-2bfbfe2a6dc7) |
| **Leadership** | Leadership Fundamentals for Young Professionals | CQPS | Nov 2026 | `CQPS-LDR-2026-0023` · Score: `100%` |
| **Prof. Dev.** | Environmental Aspects, Impacts & Risk Assessment | CQPS | Dec 2026 | `CQPS-PRO-2026-0032` · Score: `100%` |

### KUET ECE Laboratory Foundation

`Digital Electronics Lab (7400-series ICs & sequential logic)` · `Analog Electronics Lab (op-amps, diodes, transistors, bench testing)` · `Signal Processing Lab` · `C Programming Lab` · `C++ OOP Lab`

### Technical Stack

| Currently Working With | Actively Learning & Exploring |
| :--- | :--- |
| **HDL & Simulation:** Verilog HDL, Icarus Verilog, GTKWave, Robei EDA, Proteus | **Next Hardware Steps:** SystemVerilog, FPGA Prototyping & Synthesis |
| **Programming & Tools:** C, C++, Git / GitHub | **Architecture & Tools:** Python, Computer Architecture, Static Timing Analysis |
| **Hardware Foundations:** Combinational & Sequential Logic, FSMs, Op-Amps, Breadboarding, Arduino | **Research Direction:** Digital IC Design, VLSI, ASIC Flow & Semiconductor Devices |

---

## Beyond the Circuit — NeoLearnia & Leadership

Engineering has the greatest leverage when paired with clear teaching, disciplined execution, and empathy for learners. Outside coursework, I contribute to **NeoLearnia**, an educational entrepreneurship initiative building digital learning experiences.

- **Digital Learning & Content Development:** Structuring foundational and technical concepts for clarity over rote memorization.
- **Teaching & Mentorship:** Communicating engineering ideas accessibly to peers and learners.
- **Operations & Collaboration:** Hands-on experience in team coordination, ownership, and financial management.

---

<div align="center">

### Let's Connect

Interested in **undergraduate research**, **VLSI / digital hardware internships**, **open-source RTL collaboration**, or **educational technology**?

[Verilog Library](https://github.com/AnasAhmadNirob/Verilog-HDL-Initial-Stage) · [LinkedIn](https://www.linkedin.com/in/anasahmadnirob/) · [Email](mailto:anasahmadnirob21@gmail.com)

<br />

<sub><b>Md. Anas Ahmad Nirob</b> · Dept. of ECE, KUET · Khulna, Bangladesh · <i>Exploring Digital Systems, One Circuit at a Time.</i></sub>

</div>
