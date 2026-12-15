<div align="center">

<a href="mailto:supratimpaul06dev@gmail.com"><img src="https://raw.githubusercontent.com/supratim-paul/supratim-paul/main/assets/hero.svg" alt="Full stack apps built secure, shipped live. Supratim Paul is a software developer in Siliguri, India. Email Supratim." width="100%" /></a>

</div>

<br/>

**Jump to:** [What you get](#what-you-get) · [How I build](#how-i-build) · [Projects](#featured-projects) · [Experience](#experience) · [Skills](#skills) · [Questions](#questions)

---

## The problem I solve

A working demo is the easy part. A hiring team needs to know the app copes with many users at once, hostile input and a dropped connection. I build each project around those three questions, and the evidence is in the code you can open.

| Question a team asks | What I built | Where to look |
|:--|:--|:--|
| Does it work with many users at once? | Conflict free live editing with shared cursors and presence | Syncpad |
| Does it survive hostile input? | Rate limiting, bcrypt, Origin checks and SSRF protection | WebGuard and Syncpad |
| Does it recover from failure? | Reconnect, heartbeats, graceful shutdown, cached data with stale fallback | Syncpad and Overhead |
| Is the data model sound? | Relational SQL schemas with history and restore | Syncpad, WebGuard, Overhead |
| Is it deployed and tested? | GitHub Actions CI and live Render deployments | WebGuard and Overhead |
| Can I work close to hardware? | ESP32 firmware, voltage dividers, Firebase sync | AeroSync |

---

## What you get

Hiring a developer means betting on how they handle the parts nobody sees. These are the outcomes my projects already show.

- **Edits that merge instead of overwrite.** Syncpad uses Yjs and WebSockets so many people can edit one document at once, with shared cursors and presence.
- **A clear security verdict.** WebGuard checks SSL validity, security headers and phishing patterns, then returns a 0 to 100 risk score.
- **Sessions that recover.** Heartbeats, automatic reconnect and graceful shutdown keep Syncpad sessions stable when a connection drops.
- **Faster queries.** Indexes on frequently queried columns reduced SQL execution time during my GirlScript Foundation contributions.
- **Software that reaches hardware.** AeroSync reads five sensor values on an ESP32, raises a local alert and syncs to Firebase every 3 seconds.

<br/>

<div align="center">

<img src="https://raw.githubusercontent.com/supratim-paul/supratim-paul/main/assets/tagline.svg" alt="Secure by default. Reliable by design. Live for anyone to try." width="100%" />

</div>

---

## How I build

1. **Model the data and the risks first.** I design the relational SQL schema, then add authentication, rate limits and input checks before any feature work.
2. **Build the API and the interface together.** Node.js or FastAPI behind a React or plain JavaScript front end, so the two never drift apart.
3. **Ship it live.** Every web project below is deployed on Render, most with GitHub Actions CI and PostgreSQL on Neon, so you can open the result before you write to me.

---

## Featured projects

Ordered by technical depth, strongest first.

### 1. Syncpad, a real time collaborative editor

**[Live demo](https://syncpad-dqoh.onrender.com)** · Node.js, React, WebSockets, Yjs, PostgreSQL

Multiple people edit the same code or notes room at once, and every change merges without conflict.

- **Sync:** Yjs CRDT over WebSockets with shared cursors and presence
- **Access control:** JWT in HttpOnly cookies, rotating 30 day refresh tokens, invite link rooms, and owner and member roles checked again on every WebSocket connection
- **Storage:** users, rooms and document snapshots in PostgreSQL, with version history and restore
- **Hardening:** rate limiting, bcrypt hashing, Origin checks and security headers, deployed on Render with Neon PostgreSQL

### 2. WebGuard, a website security scanner

**[Live demo](https://webguard-9qzh.onrender.com)** · **[Source](https://github.com/supratim-paul/webguard)** · Node.js, PostgreSQL, JWT

Paste a URL and get a 0 to 100 risk score, with every scan saved to your history.

- **Scanning:** SSL validity, security headers and phishing patterns
- **Dashboard:** multi page and animated, with light and dark themes
- **Safe by design:** rate limiting, bcrypt hashing and SSRF protection that blocks private network targets
- **Delivery:** GitHub Actions CI, live on Render with Neon PostgreSQL
- **Companion:** [WebGuard Extension](https://github.com/supratim-paul/webguard_extension) runs the same checks from Chrome through a FastAPI backend

### 3. Overhead, a live 3D satellite tracker

**[Live demo](https://overhead-iz7f.onrender.com)** · Python, FastAPI, React, CesiumJS, SQLite

Thousands of satellites move on a 3D globe, with pass predictions for your own location.

- **Orbits:** SGP4 propagation in a Web Worker keeps the interface responsive
- **Data pipeline:** FastAPI pulls TLE data from CelesTrak with memory and disk caching, stale data and snapshot fallback, and a SQLite history of every TLE
- **Delivery:** GitHub Actions CI, live on Render

### 4. AeroSync, an ESP32 environmental and safety monitor

C++ on Arduino, ESP32, Firebase Realtime Database

A hardware, firmware and web project. It reads temperature, humidity, carbon monoxide, gas and smoke, and flame, then shows status on LEDs, a buzzer and a live dashboard.

- **Firmware:** 60 second warm up, clean air calibration, and hysteresis so alerts do not flicker
- **Dashboard:** served from the device with a status banner, sensor cards and trend charts with alert limit lines
- **Cloud:** readings upload every 3 seconds, and the device accepts remote mute and recalibrate commands
- **Electronics:** 5 V gas sensors reach the 3.3 V analog pins through resistor voltage dividers

### Stack by project

| Project | Front end | Back end | Data | Delivery |
|:--|:--|:--|:--|:--|
| Syncpad | React | Node.js, WebSockets, Yjs | PostgreSQL on Neon | Render |
| WebGuard | Multi page animated dashboard | Node.js, JWT | PostgreSQL on Neon | GitHub Actions, Render |
| Overhead | React, CesiumJS | Python, FastAPI | SQLite | GitHub Actions, Render |
| AeroSync | Dashboard served by the device | C++ on ESP32 | Firebase Realtime Database | Arduino IDE |

<sub>Also on GitHub: [Library Management System](https://github.com/supratim-paul/library-management-system), a Python and SQLite command line app with fines, overdue tracking and reports.</sub>

---

## Experience

**Open source contributor, GirlScript Foundation** · September 2025 to May 2026

- Added indexes on frequently queried columns, which reduced SQL query execution time
- Wrote shared input validation utilities for core input flows, which reduced runtime errors
- Built client side form validation, which reduced invalid form submissions

---

## Skills

| Area | Tools |
|:--|:--|
| Languages | Python, JavaScript, SQL |
| Backend and data | Node.js, FastAPI, REST APIs, JWT, PostgreSQL, SQLite |
| Frontend | React, HTML and CSS, Tailwind |
| Tools | Git, GitHub, GitHub Actions, command line |

**Education:** Bachelor of Computer Application, expected 2028, Siliguri Institute of Technology

**Certifications:** Oracle Cloud Infrastructure Certified AI Foundations Associate, Oracle · Getting Started with Artificial Intelligence, IBM

**Languages spoken:** English, Hindi, Bengali

---

## GitHub activity

<div align="center">

<img src="https://raw.githubusercontent.com/supratim-paul/supratim-paul/main/assets/trophies.svg" alt="GitHub totals: contributions, repositories, followers, stars and streaks" width="100%" />

<img src="https://raw.githubusercontent.com/supratim-paul/supratim-paul/main/assets/activity.svg" alt="Contribution activity over the last year" width="100%" />

<img src="https://raw.githubusercontent.com/supratim-paul/supratim-paul/output/snake-olive.svg" alt="Contribution snake" width="100%" />

</div>

---

## Questions

<details>
<summary><b>What roles are you looking for?</b></summary>

<br/>

Internships and freelance work in full stack and backend development.

</details>

<details>
<summary><b>Can I try your projects before I write?</b></summary>

<br/>

Yes. Syncpad, WebGuard and Overhead each have a live demo linked above. AeroSync runs on an ESP32, so it has no public demo.

</details>

<details>
<summary><b>Which stack do you use most?</b></summary>

<br/>

Node.js, React and PostgreSQL for web products, and Python with FastAPI for APIs and data services.

</details>

<details>
<summary><b>How do you handle security?</b></summary>

<br/>

bcrypt password hashing, JWT in HttpOnly cookies with rotating refresh tokens, rate limiting, Origin checks, security headers, and SSRF protection on URL scanning.

</details>

<details>
<summary><b>Have you worked on a shared codebase?</b></summary>

<br/>

Yes. I contributed to GirlScript Foundation from September 2025 to May 2026, covering SQL indexing, shared input validation and client side form validation.

</details>

<details>
<summary><b>Do you have hardware experience?</b></summary>

<br/>

AeroSync is my hardware build: ESP32 firmware in C++, four sensor modules, LED and buzzer alerts, and Firebase sync.

</details>

<details>
<summary><b>Which project should I open first?</b></summary>

<br/>

Syncpad. It shows real time sync, authentication, storage and deployment in one app.

</details>

<details>
<summary><b>Do you work in Python as well as JavaScript?</b></summary>

<br/>

Yes. Overhead runs on a FastAPI backend, and the Library Management System is written in Python with SQLite. My web front ends and Node.js services are JavaScript.

</details>

<details>
<summary><b>When do you finish your degree?</b></summary>

<br/>

I expect to complete my Bachelor of Computer Application at Siliguri Institute of Technology in 2028.

</details>

<details>
<summary><b>How do I reach you?</b></summary>

<br/>

Email [supratimpaul06dev@gmail.com](mailto:supratimpaul06dev@gmail.com) or message me on [LinkedIn](https://www.linkedin.com/in/supratim-paul). My [portfolio site](https://supratimpaul-portfolio.netlify.app/) has more detail.

</details>

---

Every web project above has a live demo, so you can check the work before you write.

<div align="center">

<a href="mailto:supratimpaul06dev@gmail.com"><img src="https://raw.githubusercontent.com/supratim-paul/supratim-paul/main/assets/cta.svg" alt="Open to internships and freelance work. Email Supratim." width="100%" /></a>

</div>
