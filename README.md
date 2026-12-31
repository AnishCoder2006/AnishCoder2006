<h1 align="center">Anish S H</h1>

<p align="center">
<picture><source media="(prefers-color-scheme: dark)" srcset="assets/typing-dark.svg"><img src="assets/typing-light.svg" alt="Backend and DevOps, Go and Kubernetes. Security for AI agents on Kubernetes. Measure, break, fix, measure again."></picture>
</p>

<p align="center">
<a href="https://anish-sh.vercel.app"><img src="assets/link-portfolio.svg" height="34" alt="Portfolio"></a>
<a href="https://www.linkedin.com/in/anish-s-h"><img src="assets/link-linkedin.svg" height="34" alt="LinkedIn"></a>
<a href="https://leetcode.com/u/AnishCoder2006/"><img src="assets/link-leetcode.svg" height="34" alt="LeetCode Knight, 1905"></a>
</p>

I'm a third-year computer science student at DSCE, Bengaluru (class of 2028). I work on backend systems and Kubernetes, and I contribute to CNCF projects, mostly on security policy and observability. I like to build something, break it on purpose, and keep the numbers.

## Open source

**38 merged pull requests in 9 projects, 29 of them in CNCF projects.** Click a card to see the pull requests.

<p align="center">
<a href="https://github.com/pulls?q=is%3Apr+is%3Amerged+author%3AAnishCoder2006+org%3Akubescape"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/oss/kubescape-dark.svg"><img src="assets/oss/kubescape-light.svg" width="410" alt="Kubescape: 19 merged pull requests. New prioritize command, CEL admission policies and fixes to the auto-fixer"></picture></a>
<a href="https://github.com/pulls?q=is%3Apr+is%3Amerged+author%3AAnishCoder2006+org%3Aopen-telemetry"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/oss/opentelemetry-dark.svg"><img src="assets/oss/opentelemetry-light.svg" width="410" alt="OpenTelemetry Go: 4 merged pull requests. Exporters now honor the Shutdown deadline during an in-flight export"></picture></a>
<a href="https://github.com/pulls?q=is%3Apr+is%3Amerged+author%3AAnishCoder2006+org%3Aopencost"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/oss/opencost-dark.svg"><img src="assets/oss/opencost-light.svg" width="410" alt="OpenCost: 3 merged pull requests. Fixed a panic on shutdown and unit prices wrongly added together"></picture></a>
<a href="https://github.com/pulls?q=is%3Apr+is%3Amerged+author%3AAnishCoder2006+org%3Ajaegertracing"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/oss/jaeger-dark.svg"><img src="assets/oss/jaeger-light.svg" width="410" alt="Jaeger: 3 merged pull requests. Requests in flight finish on shutdown, safer index clean-up and rollover"></picture></a>
</p>

<p align="center">
<a href="https://github.com/SdSarthak/AegisAI/pulls?q=is%3Apr+is%3Amerged+author%3AAnishCoder2006"><img src="assets/oss/aegisai.svg" height="32" alt="AegisAI: 3 merged"></a>
<a href="https://github.com/pulls?q=is%3Apr+is%3Amerged+author%3AAnishCoder2006+org%3Aunikraft"><img src="assets/oss/unikraft.svg" height="32" alt="Unikraft: 2 merged"></a>
<a href="https://github.com/pulls?q=is%3Apr+is%3Amerged+author%3AAnishCoder2006+org%3Akeploy"><img src="assets/oss/keploy.svg" height="32" alt="Keploy: 2 merged"></a>
<a href="https://github.com/edulinq/autograder-server/pulls?q=is%3Apr+is%3Amerged+author%3AAnishCoder2006"><img src="assets/oss/autograder-server.svg" height="32" alt="Autograder Server: 1 merged"></a>
<a href="https://github.com/GitMetricsLab/github_tracker/pulls?q=is%3Apr+is%3Amerged+author%3AAnishCoder2006"><img src="assets/oss/github-tracker.svg" height="32" alt="GitHub Tracker: 1 merged"></a>
</p>

Some of that work:

- **Kubescape** [#7153](https://github.com/kubescape/kubescape/pull/7153): added the `kubescape prioritize` command
- **Kubescape** [#259](https://github.com/kubescape/cel-admission-library/pull/259): CEL admission policies for the API server's profiling, audit and lookup settings
- **OpenTelemetry Go** [#9718](https://github.com/open-telemetry/opentelemetry-go/pull/9718): `Shutdown` now honors its deadline while an export is in flight
- **Jaeger** [#10466](https://github.com/jaegertracing/jaeger/pull/10466): remote storage lets requests in flight finish before it shuts down
- **OpenCost** [#4458](https://github.com/opencost/opencost/pull/4458): no more panic on shutdown when Kubernetes is disabled

## Featured projects

<table>
<tr>
<td width="50%" valign="top">
<a href="https://github.com/AnishCoder2006/KubeGaurd"><img src="assets/kubeguard.webp" alt="KubeGuard holding a scale-to-zero request until a person approves it"></a>

### [KubeGuard](https://github.com/AnishCoder2006/KubeGaurd)

A security gateway between AI agents and Kubernetes. It checks every tool call against policy, dry-runs it, and holds risky changes until a person approves.

**33 of 33 attacks and risky actions refused or held**, while 21 of 21 normal tasks still worked. Adds 21 ms per read call (p50). [Results](https://github.com/AnishCoder2006/KubeGaurd#results)

`Go` `MCP` `CEL` `Kubernetes` `Helm` `OpenTelemetry`

</td>
<td width="50%" valign="top">
<a href="https://github.com/AnishCoder2006/Code-Xync"><img src="assets/codexync.webp" alt="Two people editing the same C++ file in CodeXync"></a>

### [CodeXync](https://github.com/AnishCoder2006/Code-Xync)

A code editor several people can use at once. Code runs in a locked-down Docker sandbox, and AI fixes are tested before anyone can accept them.

**0 of 2,368 edits lost** while a sync server, Redis and a worker were killed during live editing. [Chaos report](https://github.com/AnishCoder2006/Code-Xync/blob/main/benchmarks/results/chaos-report.md)

`TypeScript` `Next.js` `Yjs` `Redis` `PostgreSQL` `Docker`

</td>
</tr>
<tr>
<td width="50%" valign="top">
<a href="https://github.com/AnishCoder2006/Gradely"><img src="assets/gradely.webp" alt="A student grade sheet in Gradely with GPA and credits"></a>

### [Gradely](https://github.com/AnishCoder2006/Gradely) · [live](https://gradely-virid.vercel.app)

Student records for admins, teachers and students: grades, attendance and fees, with live updates and signature-checked Razorpay payments.

**A payment event delivered twice is processed once**, one of 32 backend tests that run on every push. [How it's checked](https://github.com/AnishCoder2006/Gradely#engineering-highlights)

`TypeScript` `React` `Express` `MongoDB` `Redis` `Socket.IO`

</td>
<td width="50%" valign="top">
<a href="https://github.com/AnishCoder2006/Digital-Heroes"><img src="assets/digital-heroes.webp" alt="Digital Heroes dashboard showing golf scores"></a>

### [Digital Heroes](https://github.com/AnishCoder2006/Digital-Heroes) · [live](https://digital-heroes-chi-teal.vercel.app)

A subscription platform for golf score tracking, a monthly prize draw and charity giving. Row-level security in the database guards each user's data.

**16 tests cover the draw, prize and score rules**, which are written as pure functions. [Tests](https://github.com/AnishCoder2006/Digital-Heroes/tree/main/digital-heroes/src/tests)

`TypeScript` `Next.js` `Supabase` `PostgreSQL`

</td>
</tr>
</table>

<details>
<summary><b>More projects</b></summary>
<br>

- **[HirePulse](https://github.com/AnishCoder2006/HirePulse)**: job-hunt platform that tailors a résumé to each posting and runs mock interviews by voice. `React` `Node.js` `BullMQ` `FastAPI` `LangGraph`
- **[Science Diagram Maker](https://github.com/AnishCoder2006/ScienceExperiment-)** ([live](https://science-experiment-nine.vercel.app)): generates animated science diagrams and checks each one in code before a person reviews it. `Next.js` `TypeScript` `Gemini API`
- **[DayFlow HRMS](https://github.com/AnishCoder2006/DayFlow-)**: HR management system built by a team of four at the Odoo hackathon.

</details>

## Tech stack

<table>
<tr><td><b>Languages</b></td><td><img src="assets/stack/go.svg" height="32" alt="Go"> <img src="assets/stack/typescript.svg" height="32" alt="TypeScript"> <img src="assets/stack/javascript.svg" height="32" alt="JavaScript"> <img src="assets/stack/python.svg" height="32" alt="Python"> <img src="assets/stack/cpp.svg" height="32" alt="C++"> <img src="assets/stack/c.svg" height="32" alt="C"></td></tr>
<tr><td><b>Cloud native</b></td><td><img src="assets/stack/kubernetes.svg" height="32" alt="Kubernetes"> <img src="assets/stack/docker.svg" height="32" alt="Docker"> <img src="assets/stack/helm.svg" height="32" alt="Helm"> <img src="assets/stack/nginx.svg" height="32" alt="Nginx"> <img src="assets/stack/linux.svg" height="32" alt="Linux"> <img src="assets/stack/github-actions.svg" height="32" alt="GitHub Actions"></td></tr>
<tr><td><b>Observability and security</b></td><td><img src="assets/stack/opentelemetry.svg" height="32" alt="OpenTelemetry"> <img src="assets/stack/prometheus.svg" height="32" alt="Prometheus"> <img src="assets/stack/grafana.svg" height="32" alt="Grafana"> <img src="assets/stack/trivy.svg" height="32" alt="Trivy"></td></tr>
<tr><td><b>Backend</b></td><td><img src="assets/stack/node-js.svg" height="32" alt="Node.js"> <img src="assets/stack/express.svg" height="32" alt="Express"> <img src="assets/stack/fastapi.svg" height="32" alt="FastAPI"> <img src="assets/stack/socket-io.svg" height="32" alt="Socket.IO"> <img src="assets/stack/bullmq.svg" height="32" alt="BullMQ"></td></tr>
<tr><td><b>Data</b></td><td><img src="assets/stack/postgresql.svg" height="32" alt="PostgreSQL"> <img src="assets/stack/mongodb.svg" height="32" alt="MongoDB"> <img src="assets/stack/redis.svg" height="32" alt="Redis"> <img src="assets/stack/qdrant.svg" height="32" alt="Qdrant"></td></tr>
<tr><td><b>Frontend</b></td><td><img src="assets/stack/react.svg" height="32" alt="React"> <img src="assets/stack/next-js.svg" height="32" alt="Next.js"> <img src="assets/stack/redux-toolkit.svg" height="32" alt="Redux Toolkit"> <img src="assets/stack/tailwind-css.svg" height="32" alt="Tailwind CSS"></td></tr>
<tr><td><b>AI</b></td><td><img src="assets/stack/mcp.svg" height="32" alt="MCP"> <img src="assets/stack/langgraph.svg" height="32" alt="LangGraph"></td></tr>
</table>
