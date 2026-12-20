<a href="https://verma0118.github.io"><img src="assets/header.svg" alt="Aarav Verma. Aerospace Engineering at UIUC with a minor in Computer Science. UAV hardware, structural analysis, and the software that flies it. Currently project manager on the Haylon Technologies interceptor UAV at NOBE." width="100%"></a>

<p align="center">
  <a href="https://verma0118.github.io"><img alt="Portfolio" src="https://img.shields.io/badge/Portfolio-verma0118.github.io-6CC497?style=for-the-badge&labelColor=23262B&color=2E3236"></a>
  <a href="https://verma0118.github.io/resume.pdf"><img alt="Resume" src="https://img.shields.io/badge/Resume-PDF-6CC497?style=for-the-badge&labelColor=23262B&color=2E3236"></a>
  <a href="https://www.linkedin.com/in/aaravverma0118"><img alt="LinkedIn" src="https://img.shields.io/badge/LinkedIn-aaravverma0118-6CC497?style=for-the-badge&labelColor=23262B&color=2E3236"></a>
  <a href="mailto:aarav.verma.eng0118@gmail.com"><img alt="Email" src="https://img.shields.io/badge/Email-aarav.verma.eng0118-6CC497?style=for-the-badge&labelColor=23262B&color=2E3236"></a>
</p>

## Currently working on

### Haylon Technologies interceptor UAV
**Project Manager, NOBE** · June 2026 to present

Haylon builds hybrid battery systems for defense and electric aerospace, and partnered with NOBE on a small interceptor drone.

- Lead 6 developers across CAD, hardware, and software, merging a 4-way design competition into one airframe built on M3 heat-set inserts, and presented the work to Haylon at a midpoint review and a final presentation.
- Ran 3 build sessions: fixed the 3 first-print design failures with a V2 redesign, then brought V2 up in Betaflight, repairing a motor with deformed stator windings and a flight controller shorted by solder.
- Directed MATLAB FEA on 5 PLA components against a 2.0 safety factor, catching a camera mount failure (SF 0.995 at a 35 m/s impact) and specifying reinforcement before powered flight.
- Direct development of a Python vision pipeline that locks onto a test drone and reports live distance, bearing, and time to intercept, built to steer the UAV through an ESP32 via Betaflight MSP Override.

[Build log, analysis and reviews](https://verma0118.github.io/haylon-fea) · [Project paper (PDF)](https://verma0118.github.io/papers/haylon-interceptor-paper.pdf) · [Intercept sim](https://github.com/Verma0118/haylon-intercept-sim)

<img src="assets/numbers.svg" alt="Haylon interceptor by the numbers: 6 developers led, 3 build sessions, 5 FEA studies reviewed, a 0.995 safety factor caught, and a 31-page project paper." width="100%">

## Selected work

<table>
  <tr>
    <td width="50%" valign="top">
      <a href="https://verma0118.github.io/haylon-fea#entry-2"><img src="assets/build.jpg" alt="The fully assembled interceptor standing on its landing legs, with the black fuselage, four arms and red motor caps" width="100%"></a>
      <br><b>Interceptor build</b>
      <br>Four build entries from printed parts to an airframe that arms in Betaflight and spins all four motors.
    </td>
    <td width="50%" valign="top">
      <a href="https://verma0118.github.io/haylon-fea#analysis"><img src="assets/fea.jpg" alt="Von Mises stress plot of the interceptor camera mount under a side impact, peaking near PLA yield at the attachment corner" width="100%"></a>
      <br><b>Interceptor stress analysis</b>
      <br>Five MATLAB PDE Toolbox studies; the camera mount came back at a 0.99 safety factor and was flagged for reinforcement.
    </td>
  </tr>
  <tr>
    <td width="50%" valign="top">
      <a href="https://github.com/Verma0118/haylon-intercept-sim"><img src="assets/sim.jpg" alt="Haylon Intercept Sim during the guidance phase, with the interceptor tracking an inbound target" width="100%"></a>
      <br><b>Haylon Intercept Sim</b>
      <br>Browser simulation of the interceptor's guidance law against straight, weaving, and erratic targets, built before any hardware.
    </td>
    <td width="50%" valign="top">
      <a href="https://verma0118.github.io/#simulation-projects"><img src="assets/controller.jpg" alt="Pitch angle response to a step command with sensor noise and a wind disturbance" width="100%"></a>
      <br><b>Cascaded flight controller</b>
      <br>Simulink rate/angle PID for a multi-axis UAV, cutting peak overshoot from 40% to 10%.
    </td>
  </tr>
</table>

## Previous work

**Tarform** · Mechanical Design Engineer Intern (Part-Time) · Aug 2026 to Oct 2026<br>
Manufacturing drawings and GD&T (ASME Y14.5) in SolidWorks for machined and fabricated motorcycle components, including a back rack assembly.

**NOBE** · Engineering Lead, Canary Drone Project · Feb 2026 to May 2026<br>
Toroidal propeller redesign in Fusion 360 (~11% thrust efficiency gain at 4 to 6k RPM in ANSYS Fluent, FEA FoS above 2.0) and a modular UAV airframe presented at the Cozad New Venture Challenge.

**Ghost Electric Motorcycles** · Drivetrain Engineer · Aug 2025 to Jan 2026<br>
Drivetrain frame and rear swingarm in SolidWorks, reverse-engineered from the 2010 Kawasaki ZX-6R to match OEM anti-squat and pivot geometry, validated in ANSYS FEA and MATLAB.

## Software

| Project | What it does |
| --- | --- |
| [Haylon Intercept Sim](https://github.com/Verma0118/haylon-intercept-sim) | Guidance-law simulation for the interceptor, in the browser |
| [Volant Compliance Autopilot](https://volant-compliance.vercel.app/) | Turns a drone walkaround video into a Part 135-style compliance log (live demo) |
| [email-agent](https://github.com/Verma0118/email-agent) | Claude Code agent for students: coffee-chat outreach (draft only) and a job search pipeline |
| [nobe-email-agent](https://github.com/Verma0118/nobe-email-agent) | Finds client companies and drafts outreach for NOBE's committees, with a shared brain so no one is emailed twice |
| [TVC Simulator](https://github.com/Verma0118/TVC_Simulator_V1) | Thrust vector control simulator in Python |

## Toolbox

<img src="assets/toolbox.svg" alt="Toolbox. CAD and design: Siemens NX, SolidWorks, Fusion 360, Onshape, GD&T, 3D printing. Simulation and analysis: ANSYS FEA, ANSYS Fluent, MATLAB PDE Toolbox, Simulink. Software: Python, MATLAB, TypeScript, React, OpenCV, Betaflight." width="100%">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/Verma0118/Verma0118/output/snake-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/Verma0118/Verma0118/output/snake-light.svg">
  <img alt="Contribution graph animated as a snake eating the squares" src="https://raw.githubusercontent.com/Verma0118/Verma0118/output/snake-dark.svg" width="100%">
</picture>
