<h1 align="center">Anish S H</h1>

<p align="center">
  Full-stack developer focused on backend and distributed systems · CS undergrad, Bengaluru
</p>

<p align="center">
  <a href="https://www.linkedin.com/in/anish-s-h"><img src="https://img.shields.io/badge/LinkedIn-0A66C2?style=flat&logo=linkedin&logoColor=white" alt="LinkedIn"/></a>
  <a href="https://leetcode.com/u/AnishCoder2006/"><img src="https://img.shields.io/badge/LeetCode-Knight%20·%201905-FFA116?style=flat&logo=leetcode&logoColor=black" alt="LeetCode"/></a>
  <img src="https://img.shields.io/badge/CodeChef-2★%20·%201523-5B4638?style=flat&logo=codechef&logoColor=white" alt="CodeChef"/>
</p>

---

I build systems and then measure them. I care about what happens under concurrency, failure and load more than about adding features, and I keep the numbers to back up what I claim.

- **Now:** building [CodeXync](https://github.com/AnishCoder2006/Code-Xync), a real-time collaborative code editor with sandboxed execution
- **Open source:** 3 merged PRs to the [OpenTelemetry Go SDK](https://github.com/open-telemetry/opentelemetry-go/pulls?q=is%3Apr+is%3Amerged+author%3AAnishCoder2006), 4 merged in GSSoC 2026
- **Interested in:** distributed systems, observability, reliability engineering

## Projects

### [CodeXync](https://github.com/AnishCoder2006/Code-Xync): real-time collaborative code editor

<a href="https://github.com/AnishCoder2006/Code-Xync"><img src="https://raw.githubusercontent.com/AnishCoder2006/Code-Xync/main/docs/images/collaboration.png" alt="Two users editing the same file in CodeXync" width="720"/></a>

Several people edit one file together, run it in a locked-down Docker sandbox, and accept AI fixes only after they have been tested.

- Yjs CRDTs synced across 2 server nodes through Redis, with anti-entropy repair: **p50 7.5 ms / p95 62 ms** edit latency at 10 users
- Found a race that let **192 of 200** concurrent runs past a cap of 50; fixed it with an atomic Redis Lua script and crash-safe leases (**exactly 50**)
- Chaos drill (sync node, Redis and worker killed under live editing): **0 of 2,368 edits lost**, recovery in 38–103 ms
- OpenTelemetry tracing through the job queue into the container, SLO burn-rate alerts, Trivy-scanned releases with SBOMs

`Next.js` `TypeScript` `Node.js` `Yjs` `Redis` `BullMQ` `PostgreSQL` `Docker` `FastAPI` `LangGraph` `Qdrant` `OpenTelemetry`

### [Gradely](https://github.com/AnishCoder2006/Gradely): student record management system

Admin, teacher and student portals. Razorpay payments trigger an event-driven pipeline with idempotent consumers, so a payment is never processed twice, and the app keeps working with Redis or the message broker switched off.

`React` `Redux Toolkit` `Express` `MongoDB` `Redis` `Socket.IO` `Razorpay` `Docker`

### [HirePulse](https://github.com/AnishCoder2006/HirePulse): AI job-hunt platform

Live job listings with background processing on BullMQ, résumé and cover-letter tailoring per posting, and a LangGraph mock-interview agent with voice input.

`React` `Node.js` `MongoDB` `Redis` `BullMQ` `FastAPI` `LangGraph` `Gemini`

<details>
<summary><b>Hackathon projects</b></summary>
<br/>

- **[VoiceShield](https://github.com/AnishCoder2006/SIH26104-AI-Clone-Detector)** (Smart India Hackathon): detects spoofed and AI-cloned voices, with PyTorch and ONNX inference, English and Indic languages
- **[DayFlow HRMS](https://github.com/AnishCoder2006/DayFlow-)** (Odoo hackathon, team of 4): full-stack HR management system

</details>

## Open source

Merged into [open-telemetry/opentelemetry-go](https://github.com/open-telemetry/opentelemetry-go):

- [#9716](https://github.com/open-telemetry/opentelemetry-go/pull/9716) `sdk/metric/metricdata`: document every metric aggregation kind
- [#9748](https://github.com/open-telemetry/opentelemetry-go/pull/9748) `log`: document the `EnabledParameters` fields
- [#9749](https://github.com/open-telemetry/opentelemetry-go/pull/9749) `sdk/trace`: document how each `SamplingResult` field affects a span

**GirlScript Summer of Code 2026:** 4 merged PRs across 2 projects

- [AegisAI](https://github.com/SdSarthak/AegisAI), an open-source AI governance and compliance platform:
  [#987](https://github.com/SdSarthak/AegisAI/pull/987) refactored API docstrings and improved test coverage ·
  [#861](https://github.com/SdSarthak/AegisAI/pull/861) fixed Windows venv commands in README and CONTRIBUTING ·
  [#864](https://github.com/SdSarthak/AegisAI/pull/864) updated the copyright notice
- [GitHub Tracker](https://github.com/GitMetricsLab/github_tracker), which monitors GitHub user activity:
  [#557](https://github.com/GitMetricsLab/github_tracker/pull/557) improved the username input page with a loading state and better error handling

## Tech

**Languages:** TypeScript, JavaScript, Python, Go, C++, C<br/>
**Backend:** Node.js, Express, FastAPI, BullMQ, WebSockets, Socket.IO<br/>
**Frontend:** React, Next.js, Redux Toolkit, Tailwind CSS<br/>
**Data:** PostgreSQL, MongoDB, Redis, Qdrant<br/>
**Infra:** Docker, Linux, Nginx, GitHub Actions, OpenTelemetry, Grafana<br/>
**AI:** LangGraph, RAG, MCP

<p align="center">
  <img height="165" src="https://streak-stats.demolab.com/?user=AnishCoder2006&theme=tokyonight&hide_border=true" alt="GitHub streak"/>
  <img height="165" src="https://github-stats-extended.vercel.app/api/top-langs?username=AnishCoder2006&langs_count=6&layout=compact&theme=tokyonight&hide_border=true" alt="Top languages"/>
</p>
