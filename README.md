<h1 align="center">Anish S H</h1>

<p align="center">
  <img src="https://readme-typing-svg.demolab.com?font=JetBrains+Mono&weight=600&size=22&duration=3000&pause=900&color=58A6FF&center=true&vCenter=true&width=700&lines=Backend+%26+DevOps%2C+Go+and+Kubernetes;Security+for+AI+agents+on+Kubernetes;Measure%2C+break%2C+fix%2C+measure+again" alt="Backend and DevOps, Go and Kubernetes"/>
</p>

<p align="center">
  <a href="https://anish-sh.vercel.app"><img src="https://img.shields.io/badge/Portfolio-FF5A1F?style=flat&logo=vercel&logoColor=white" alt="Portfolio"/></a>
  <a href="https://www.linkedin.com/in/anish-s-h"><img src="https://img.shields.io/badge/LinkedIn-0A66C2?style=flat&logo=linkedin&logoColor=white" alt="LinkedIn"/></a>
  <a href="https://leetcode.com/u/AnishCoder2006/"><img src="https://img.shields.io/badge/LeetCode-Knight%20·%201905-FFA116?style=flat&logo=leetcode&logoColor=black" alt="LeetCode"/></a>
</p>

---

```ts
const anish = {
  role:        "3rd-year CS undergrad @ DSCE Bengaluru (CSE '28), backend and DevOps",
  building:    "KubeGuard: a security gateway for AI agents on Kubernetes (Go)",
  focus:       ["backend systems", "kubernetes", "observability", "reliability"],
  openSource:  { total: 20, projects: 8 },   // merged PRs
  cncf:        ["opentelemetry-go", "kubescape", "opencost", "jaeger"],
  approach:    "build it, break it on purpose, keep the numbers",
};
```

## Projects

### KubeGuard: security gateway for AI agents on Kubernetes · v0.3.0

A gateway that sits between an AI agent and Kubernetes. Every tool call is checked against a CEL policy (default deny), dry-run as the agent's service account, held for a human when it is risky, and written to a hash-chained audit log before it is forwarded.

- One-time human approval, valid for 10 minutes and bound to the exact request
- Tool pinning: if an upstream tool definition changes, it is quarantined
- Output redaction, and session taint after the agent reads logs or events
- A second wall outside the gateway (namespaced RBAC with no Secret access, Pod Security restricted, admission policy against privileged pods) that still holds with the gateway off
- Scripted test run on a laptop k3d cluster: **33 of 33 attacks refused or held, 21 of 21 normal tasks worked, +21 ms p50 per read call**

`Go` `MCP` `CEL` `Kubernetes` `Helm` `Prometheus` `Grafana` `OpenTelemetry` `Next.js` `GitHub Actions`

### [CodeXync](https://github.com/AnishCoder2006/Code-Xync): real-time collaborative code editor

<a href="https://github.com/AnishCoder2006/Code-Xync"><img src="https://raw.githubusercontent.com/AnishCoder2006/Code-Xync/main/docs/images/collaboration.png" alt="Two users editing the same file in CodeXync" width="720"/></a>

Several people edit one file together, run it in a locked-down Docker sandbox, and accept AI fixes only after they have been tested.

- Yjs CRDTs synced across 2 server nodes through Redis, with anti-entropy repair: **p50 7.5 ms / p95 62 ms** edit latency at 10 users
- Found a race that let **192 of 200** concurrent runs past a cap of 50; fixed it with an atomic Redis Lua script and crash-safe leases (**exactly 50**)
- Chaos drill (sync node, Redis and worker killed under live editing): **0 of 2,368 edits lost**, recovery in 38–103 ms
- OpenTelemetry tracing through the job queue into the container, SLO burn-rate alerts, Trivy-scanned releases with SBOMs

`Next.js` `TypeScript` `Node.js` `Yjs` `Redis` `BullMQ` `PostgreSQL` `Docker` `FastAPI` `LangGraph` `Qdrant` `OpenTelemetry`

### [Gradely](https://github.com/AnishCoder2006/Gradely): student record management system · [live demo](https://gradely-virid.vercel.app)

<a href="https://github.com/AnishCoder2006/Gradely"><img src="https://raw.githubusercontent.com/AnishCoder2006/Gradely/main/docs/images/student-grades.webp" alt="A student's grade sheet in Gradely with GPA and credits" width="720"/></a>

Admin, teacher and student portals for grades, attendance and fees. Razorpay payments are signature-checked and processed exactly once, real-time updates reach every server instance through Redis, and the app keeps working with Redis or the message broker switched off. 32 tests run in CI on every push.

`React` `TypeScript` `Redux Toolkit` `Express` `MongoDB` `Redis` `Socket.IO` `Razorpay` `Docker`

<details>
<summary><b>More projects</b></summary>
<br/>

- **[HirePulse](https://github.com/AnishCoder2006/HirePulse)**: AI job-hunt platform with background processing on BullMQ, résumé tailoring per posting, and a LangGraph mock-interview agent with voice input.<br/>`React` `Node.js` `MongoDB` `Redis` `BullMQ` `FastAPI` `LangGraph` `Gemini`
- **[Digital Heroes](https://github.com/AnishCoder2006/Digital-Heroes)** · [live demo](https://digital-heroes-chi-teal.vercel.app): subscription platform for golf score tracking, a monthly prize draw and charity giving. The draw engine and prize maths are pure functions with 16 tests; Supabase row-level security guards the data.<br/>`Next.js` `TypeScript` `Supabase` `PostgreSQL` `Razorpay`
- **[Science Diagram Maker](https://github.com/AnishCoder2006/ScienceExperiment-)** · [live demo](https://science-experiment-nine.vercel.app): asks Gemini for animated science diagrams as SVG, checks each one in code against six rules, retries once with the exact failures, and lets a reviewer approve or reject. 42 offline tests.<br/>`Next.js` `TypeScript` `Gemini API`
- **[VoiceShield](https://github.com/AnishCoder2006/SIH26104-AI-Clone-Detector)** (Smart India Hackathon): detects spoofed and AI-cloned voices, with PyTorch and ONNX inference, English and Indic languages
- **[DayFlow HRMS](https://github.com/AnishCoder2006/DayFlow-)** (Odoo hackathon, team of 4): full-stack HR management system

</details>

## Open source

**20 merged PRs across 8 projects.** Click a project to see its merged PRs.

| Project | Merged PRs | Link |
|---|---|---|
| OpenTelemetry Go (CNCF) | 4 | [PRs](https://github.com/open-telemetry/opentelemetry-go/pulls?q=is%3Apr+author%3AAnishCoder2006+is%3Amerged) |
| Kubescape (CNCF) | 4 | [PRs](https://github.com/pulls?q=is%3Apr+author%3AAnishCoder2006+is%3Amerged+org%3Akubescape) |
| OpenCost (CNCF) | 3 | [PRs](https://github.com/pulls?q=is%3Apr+author%3AAnishCoder2006+is%3Amerged+org%3Aopencost) |
| Jaeger (CNCF) | 3 | [PRs](https://github.com/pulls?q=is%3Apr+author%3AAnishCoder2006+is%3Amerged+org%3Ajaegertracing) |
| AegisAI (GSSoC 2026) | 3 | [PRs](https://github.com/SdSarthak/AegisAI/pulls?q=is%3Apr+author%3AAnishCoder2006+is%3Amerged) |
| Keploy | 1 | [PRs](https://github.com/pulls?q=is%3Apr+author%3AAnishCoder2006+is%3Amerged+org%3Akeploy) |
| Unikraft | 1 | [PRs](https://github.com/pulls?q=is%3Apr+author%3AAnishCoder2006+is%3Amerged+org%3Aunikraft) |
| GitHub Tracker (GSSoC 2026) | 1 | [PRs](https://github.com/GitMetricsLab/github_tracker/pulls?q=is%3Apr+author%3AAnishCoder2006+is%3Amerged) |

Selected work in [open-telemetry/opentelemetry-go](https://github.com/open-telemetry/opentelemetry-go):

- [#9718](https://github.com/open-telemetry/opentelemetry-go/pull/9718) `otlpmetricgrpc`, `otlpmetrichttp`: make `Shutdown` honor its deadline during an in-flight export, with tests that reproduce the hang
- [#9716](https://github.com/open-telemetry/opentelemetry-go/pull/9716) `sdk/metric/metricdata`: document every metric aggregation kind
- [#9748](https://github.com/open-telemetry/opentelemetry-go/pull/9748) `log`: document the `EnabledParameters` fields
- [#9749](https://github.com/open-telemetry/opentelemetry-go/pull/9749) `sdk/trace`: document how each `SamplingResult` field affects a span

## Tech

**Languages:** Go, TypeScript, JavaScript, Python, C++, C<br/>
**Backend:** Node.js, Express, FastAPI, BullMQ, WebSockets, Socket.IO<br/>
**DevOps and cloud-native:** Docker, Kubernetes, Helm, Linux, Nginx, GitHub Actions, OpenTelemetry, Prometheus, Grafana, Trivy<br/>
**Data:** PostgreSQL, MongoDB, Redis, Qdrant<br/>
**Frontend:** React, Next.js, Redux Toolkit, Tailwind CSS<br/>
**AI:** MCP, LangGraph, RAG

<p align="center">
  <img height="165" src="https://streak-stats.demolab.com/?user=AnishCoder2006&theme=tokyonight&hide_border=true" alt="GitHub streak"/>
  <img height="165" src="https://github-stats-extended.vercel.app/api/top-langs?username=AnishCoder2006&langs_count=6&layout=compact&theme=tokyonight&hide_border=true" alt="Top languages"/>
</p>
