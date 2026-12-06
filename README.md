# Linco

<p>
<picture>
  <source media="(prefers-reduced-motion: reduce)" srcset="assets/workbench/workbench.png">
  <img src="assets/workbench/workbench.gif" alt="Linco, AI engineer in Taiwan. An animated task moves from a checkpoint to verification." width="864">
</picture>
</p>

I build software with long-running AI agents. My work focuses on what happens between sessions, including memory, checkpoints, and verification.

<p>
  <a href="https://misty4119.github.io/upaw/"><img src="assets/dashboard/link-docs.png" width="125" alt="UPAW docs"></a>
  <a href="https://github.com/Misty4119/Syncmoney/releases"><img src="assets/dashboard/link-releases.png" width="185" alt="Syncmoney releases"></a>
  <a href="https://github.com/eonvyrt-lang/eonvyrt-blueprint"><img src="assets/dashboard/link-blueprint.png" width="168" alt="Eonvyrt Blueprint repository"></a>
  <a href="https://tokscale.ai/u/Misty4119"><img src="assets/dashboard/link-usage.png" width="104" alt="Tokscale usage profile"></a>
  <a href="mailto:misty4119@gmail.com"><img src="assets/dashboard/link-email.png" width="80" alt="Email Linco"></a>
</p>

[Workbench](#workbench) · [Projects](#projects) · [Agent workflow](#agent-workflow) · [Contact](#contact)

## Workbench

[![AI usage, Tokscale snapshot for December 2026: 68.8 billion lifetime tokens, 8,903 lifetime sessions, 133 active days in the past year and 94.6 percent cache reads.](assets/dashboard/ai-usage.png)](https://tokscale.ai/u/Misty4119)

[![GitHub activity heatmap. 143 active days on the public profile calendar from December 7, 2025 through December 6, 2026.](assets/dashboard/github-activity.png)](https://github.com/Misty4119)

December 2026 snapshots. The token total includes cache reads. The calendar reflects contributions shown on my public GitHub profile.

## Projects

[![UPAW · Persistent agents · Open repository](assets/workbench/upaw.png)](https://github.com/Misty4119/upaw)

An open-source workflow for persistent AI agents. It gives agents a way to carry goals, evidence, and the next step across sessions.

[![Syncmoney · Cross-server economy · Open repository](assets/workbench/syncmoney.png)](https://github.com/Misty4119/Syncmoney)

An economy plugin for Minecraft servers that can synchronize player balances across servers.

[![Eonvyrt Blueprint · Language research · Open repository](assets/workbench/eonvyrt.png)](https://github.com/eonvyrt-lang/eonvyrt-blueprint)

Public research notes for an agent-oriented programming language and engineering system.

## Agent workflow

I set the outcome, give agents an isolated workspace, then review the diff and test the behavior before handing off the next decision.

<details>
<summary><strong>Inspect an example run</strong> · Resuming a session after the code moved</summary>

```text
checkpoint  A passed
resume      current candidate B
verify      diff A..B, retest B
handoff     record B and evidence
```

This is an illustrative run. The session keeps the old result as history and verifies the candidate it is about to hand off.

![Scope, build, verify, and handoff. Failed verification routes back to build.](assets/profile-workflow.png)

</details>

## Contact

Open to project-based work on AI integrations, workflow automation, and developer tools. Email me with what you’re trying to build or what’s slowing you down.

台灣的 AI 工程師，可用中文來信討論 AI 整合、自動化或工具開發。

[Email me](mailto:misty4119@gmail.com)

<p>
<picture>
  <source media="(prefers-reduced-motion: reduce)" srcset="assets/workbench/relay.png">
  <img src="assets/workbench/relay.gif" width="864" alt="">
</picture>
</p>
