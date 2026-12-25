<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./assets/header-dark.svg" />
  <source media="(prefers-color-scheme: light)" srcset="./assets/header-light.svg" />
  <img alt="Md. Anas Ahmad Nirob — Aspiring RTL / VLSI Engineer at KUET" src="./assets/header-dark.svg" width="680" />
</picture>

<br />

<!-- VERILOG-BADGE:START -->
[![Verilog Library](https://img.shields.io/badge/Verilog_HDL-48_Pairs_%7C_96_.v_Files-B45309?style=flat-square&logo=github&logoColor=white)](https://github.com/AnasAhmadNirob/Verilog-HDL-Initial-Stage)
<!-- VERILOG-BADGE:END -->
[![Portfolio](https://img.shields.io/badge/Portfolio-anasahmadnirob.github.io-0F766E?style=flat-square&logo=googlechrome&logoColor=white)](https://anasahmadnirob.github.io)
[![LinkedIn](https://img.shields.io/badge/LinkedIn-Connect-0A66C2?style=flat-square&logo=linkedin&logoColor=white)](https://www.linkedin.com/in/anasahmadnirob/)
[![Email](https://img.shields.io/badge/Email-anasahmadnirob21%40gmail.com-334155?style=flat-square&logo=gmail&logoColor=white)](mailto:anasahmadnirob21@gmail.com)

</div>

---

## About Me

I am an undergraduate **Electronics and Communication Engineering (ECE)** student at **Khulna University of Engineering & Technology (KUET)**, Bangladesh — with a growing passion for semiconductor technology, VLSI design, digital systems, and embedded electronics.

My technical interests include digital logic design, Verilog HDL, RTL development, semiconductor devices, analog electronics, and programming. I enjoy exploring engineering concepts through practical implementation, circuit simulation, and hands-on projects while strengthening my theoretical foundation.

I aspire to pursue advanced studies in VLSI and semiconductor engineering, with the long-term goal of contributing to the global technology and semiconductor industry.

> **My approach:** Learn the fundamentals, build practical solutions, and keep exploring what's possible through engineering.

| Overview | Details |
| :--- | :--- |
| **Education** | B.Sc. in ECE · KUET (2.2 · 2025–Present) |
| **Focus** | RTL · Verilog HDL · Digital IC / VLSI |
| **Highlights** | 48 Verilog pairs (96 `.v` files) · 6 FSMs with waveforms |
| **Certs** | 3 Verilog HDL *(Maven Silicon, EDA Academy)* · 2 CQPS |
| **Labs** | Digital · Analog · Signals · C & C++ |
| **Open To** | Research, RTL/hardware internships & mentorship |

---

## Verilog HDL — At a Glance

<!-- VERILOG-SECTION:START -->
My main hardware repository, [**Verilog-HDL-Initial-Stage**](https://github.com/AnasAhmadNirob/Verilog-HDL-Initial-Stage), contains **48 paired design & testbench modules** (96 `.v` files) simulated with **Icarus Verilog** and **GTKWave** (MIT License) — *auto-synced from the repo on `2026-12-24`*.

<div align="center">
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./assets/verilog-map-dark.svg" />
  <source media="(prefers-color-scheme: light)" srcset="./assets/verilog-map-light.svg" />
  <img alt="Auto-synced architecture coverage map of 48 Verilog HDL design and testbench pairs across 6 categories" src="./assets/verilog-map-dark.svg" width="680" />
</picture>
</div>

**Design style:** Clean two-always-block FSMs, parameterized state encoding, async reset, latch-safe defaults, and VCD waveform testbenches.

<details>
<summary><strong>Browse All 6 Verified FSMs &amp; Key RTL Modules</strong></summary>

| Module | Type | Links |
| :--- | :--- | :--- |
| 101 Sequence Detector | Mealy FSM | [RTL](https://github.com/AnasAhmadNirob/Verilog-HDL-Initial-Stage/blob/main/101%20Detector%20Mealy/Code/design.v) · [TB](https://github.com/AnasAhmadNirob/Verilog-HDL-Initial-Stage/blob/main/101%20Detector%20Mealy/Code/test.v) · [Diagram](https://github.com/AnasAhmadNirob/Verilog-HDL-Initial-Stage/blob/main/101%20Detector%20Mealy/State%20Diagram/Screenshot%202026-12-24%20162055.png) · [Wave](https://github.com/AnasAhmadNirob/Verilog-HDL-Initial-Stage/blob/main/101%20Detector%20Mealy/Wave%20Shape/Screenshot%202026-12-24%20161951.png) |
| 1011 Sequence Detector | Moore FSM | [RTL](https://github.com/AnasAhmadNirob/Verilog-HDL-Initial-Stage/blob/main/1011%20Moore%20detector%20%28Non%20overlapping%29/Code/design.v) · [TB](https://github.com/AnasAhmadNirob/Verilog-HDL-Initial-Stage/blob/main/1011%20Moore%20detector%20%28Non%20overlapping%29/Code/test.v) · [Diagram](https://github.com/AnasAhmadNirob/Verilog-HDL-Initial-Stage/blob/main/1011%20Moore%20detector%20%28Non%20overlapping%29/State%20Diagram/Designer.png) · [Wave](https://github.com/AnasAhmadNirob/Verilog-HDL-Initial-Stage/blob/main/1011%20Moore%20detector%20%28Non%20overlapping%29/Wave%20Shape/Screenshot%202026-12-24%20164852.png) |
| 101 Sequence Detector | Moore FSM (Overlapping) | [RTL](https://github.com/AnasAhmadNirob/Verilog-HDL-Initial-Stage/blob/main/Moor%20Sequence%20Detector%20101%20%28Overlapping%29/Code/design.v) · [TB](https://github.com/AnasAhmadNirob/Verilog-HDL-Initial-Stage/blob/main/Moor%20Sequence%20Detector%20101%20%28Overlapping%29/Code/test.v) · [Diagram](https://github.com/AnasAhmadNirob/Verilog-HDL-Initial-Stage/blob/main/Moor%20Sequence%20Detector%20101%20%28Overlapping%29/State%20Diagram/Screenshot%202026-12-24%20011425.png) · [Wave](https://github.com/AnasAhmadNirob/Verilog-HDL-Initial-Stage/blob/main/Moor%20Sequence%20Detector%20101%20%28Overlapping%29/Wave%20Shape/Screenshot%202026-12-24%20011310.png) |
| Rising Edge Detector | Mealy FSM | [RTL](https://github.com/AnasAhmadNirob/Verilog-HDL-Initial-Stage/blob/main/Rising%20Edge%20Detector/Code/design.v) · [TB](https://github.com/AnasAhmadNirob/Verilog-HDL-Initial-Stage/blob/main/Rising%20Edge%20Detector/Code/test.v) · [Diagram](https://github.com/AnasAhmadNirob/Verilog-HDL-Initial-Stage/blob/main/Rising%20Edge%20Detector/State%20Diagram/Screenshot%202026-12-24%20191636.png) · [Wave](https://github.com/AnasAhmadNirob/Verilog-HDL-Initial-Stage/blob/main/Rising%20Edge%20Detector/Wave%20Shape/Screenshot%202026-12-24%20192217.png) |
| Toggle FSM | Moore FSM | [RTL](https://github.com/AnasAhmadNirob/Verilog-HDL-Initial-Stage/blob/main/Toggle%20FSM/Code/design.v) · [TB](https://github.com/AnasAhmadNirob/Verilog-HDL-Initial-Stage/blob/main/Toggle%20FSM/Code/test.v) · [Diagram](https://github.com/AnasAhmadNirob/Verilog-HDL-Initial-Stage/blob/main/Toggle%20FSM/State%20Diagram/Screenshot%202026-12-23%20223603.png) · [Wave](https://github.com/AnasAhmadNirob/Verilog-HDL-Initial-Stage/blob/main/Toggle%20FSM/Wave%20Shape/Screenshot%202026-12-23%20231141.png) |
| Traffic Light Controller | Moore FSM | [RTL](https://github.com/AnasAhmadNirob/Verilog-HDL-Initial-Stage/blob/main/Traffic%20Light/Code/design.v) · [TB](https://github.com/AnasAhmadNirob/Verilog-HDL-Initial-Stage/blob/main/Traffic%20Light/Code/test.v) · [Diagram](https://github.com/AnasAhmadNirob/Verilog-HDL-Initial-Stage/blob/main/Traffic%20Light/State%20Diagram/Screenshot%202026-12-23%20234936.png) · [Wave](https://github.com/AnasAhmadNirob/Verilog-HDL-Initial-Stage/blob/main/Traffic%20Light/Wave%20Shape/Screenshot%202026-12-23%20234814.png) |

**More Key Modules:** [8-bit ALU](https://github.com/AnasAhmadNirob/Verilog-HDL-Initial-Stage/tree/main/8Bit%20ALU) · [4-bit CLA](https://github.com/AnasAhmadNirob/Verilog-HDL-Initial-Stage/tree/main/CLA%20Logic) · [8-bit Universal Shift Reg](https://github.com/AnasAhmadNirob/Verilog-HDL-Initial-Stage/tree/main/Universal%20Shift%20Register%208bit) · [8-bit LFSR](https://github.com/AnasAhmadNirob/Verilog-HDL-Initial-Stage/tree/main/8bit%20LFSR) · [8-bit Barrel Shifters](https://github.com/AnasAhmadNirob/Verilog-HDL-Initial-Stage/tree/main/Barrel%20Shifter%208%20bit) · [Mod-N Counter](https://github.com/AnasAhmadNirob/Verilog-HDL-Initial-Stage/tree/main/Mod_N%20Counter) · [BCD Adder](https://github.com/AnasAhmadNirob/Verilog-HDL-Initial-Stage/tree/main/BCD%20adder) · [BCD to 7-Segment](https://github.com/AnasAhmadNirob/Verilog-HDL-Initial-Stage/tree/main/BCD%20to%20SEVEN%20Seg)

</details>
<!-- VERILOG-SECTION:END -->

---

## Roadmap

<div align="center">
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./assets/roadmap-dark.svg" />
  <source media="(prefers-color-scheme: light)" srcset="./assets/roadmap-light.svg" />
  <img alt="Four-stage engineering roadmap from Digital Logic and Verilog HDL to VLSI, ASIC Design, and Graduate Research" src="./assets/roadmap-dark.svg" width="680" />
</picture>
</div>

---

<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./assets/footer-dark.svg" />
  <source media="(prefers-color-scheme: light)" srcset="./assets/footer-light.svg" />
  <img alt="Let's connect for research, RTL/hardware internships, or collaboration — Md. Anas Ahmad Nirob, Dept. of ECE, KUET" src="./assets/footer-dark.svg" width="680" />
</picture>

<br />

[![Verilog Library](https://img.shields.io/badge/Verilog_Library-Explore_RTL-0F766E?style=flat-square&labelColor=111720&logo=github&logoColor=2DD4BF)](https://github.com/AnasAhmadNirob/Verilog-HDL-Initial-Stage)
[![Portfolio](https://img.shields.io/badge/Portfolio-anasahmadnirob.github.io-334155?style=flat-square&labelColor=111720&logo=googlechrome&logoColor=E2E8F0)](https://anasahmadnirob.github.io)
[![LinkedIn](https://img.shields.io/badge/LinkedIn-Connect-1D4ED8?style=flat-square&labelColor=111720&logo=linkedin&logoColor=60A5FA)](https://www.linkedin.com/in/anasahmadnirob/)
[![Email](https://img.shields.io/badge/Email-anasahmadnirob21%40gmail.com-B45309?style=flat-square&labelColor=111720&logo=gmail&logoColor=E5A93C)](mailto:anasahmadnirob21@gmail.com)

</div>
