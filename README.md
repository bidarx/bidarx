<a href="https://bidarx.github.io/bidarx/">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/banner-dark.svg">
    <source media="(prefers-color-scheme: light)" srcset="assets/banner-light.svg">
    <img alt="BIDAR — Independent Developer, Open-Source Maintainer, Visual Effects Artist" src="assets/banner-dark.svg" width="100%">
  </picture>
</a>

<br>

I am an independent developer and visual effects artist based in the Netherlands. My open-source work focuses on small, zero-dependency utilities that solve concrete problems across AI workflows, 3D asset pipelines, and media processing—built to run locally without accounts or telemetry.

<p>
  <a href="https://bidarx.github.io/bidarx/"><strong>Portfolio</strong></a> &nbsp;/&nbsp;
  <a href="https://www.bidarvfx.com/">bidarvfx.com</a> &nbsp;/&nbsp;
  <a href="https://youtube.com/@bidarvfx">YouTube</a> &nbsp;/&nbsp;
  <a href="https://instagram.com/bidarvfx">Instagram</a> &nbsp;/&nbsp;
  <a href="https://tiktok.com/@bidarvfx">TikTok</a> &nbsp;/&nbsp;
  <a href="mailto:bidarvfx@gmail.com">bidarvfx@gmail.com</a>
</p>

---

### SELECTED WORK / OPEN SOURCE

#### <img src="assets/logos/mcpvigil.svg" width="24" height="24" alt="mcpvigil symbol" valign="middle">&nbsp;&nbsp;`01` / [mcpvigil](https://github.com/bidarx/mcpvigil) &nbsp;<sub>`v0.2.0` · Python 3.10+ · Zero Dependencies · MIT</sub>

Static MCP configuration auditor for JSON and OpenAI Codex TOML files with secret detection, safe dry-run fixes, automatic backups, HTML/SARIF 2.1.0 reports, and cross-client drift diffing.

```text
$ mcpvigil check mcp.json
WARNING MCP006  mcp.json [mcpServers.demo.command]   Executable not found on PATH
ERROR   MCP008  mcp.json [mcpServers.demo.env.KEY]   Hardcoded OpenAI API Key (sk-p...3456)
WARNING MCP009  mcp.json [mcpServers.demo.autoApprove] Wildcard tool approval enabled
Summary: 1 error(s), 2 warning(s), 0 info
```

[Repository](https://github.com/bidarx/mcpvigil) &nbsp;·&nbsp; [Documentation](https://bidarx.github.io/mcpvigil/) &nbsp;·&nbsp; [Release v0.2.0](https://github.com/bidarx/mcpvigil/releases/tag/v0.2.0) &nbsp;&nbsp; [![mcpvigil CI](https://github.com/bidarx/mcpvigil/actions/workflows/ci.yml/badge.svg)](https://github.com/bidarx/mcpvigil/actions/workflows/ci.yml)

<br>

#### <img src="assets/logos/ctxslice.svg" width="24" height="24" alt="ctxslice symbol" valign="middle">&nbsp;&nbsp;`02` / [ctxslice](https://github.com/bidarx/ctxslice) &nbsp;<sub>`v0.2.0` · Python 3.10+ · CLI + Tkinter GUI · MIT</sub>

`.gitignore`-aware codebase context packer with presets, git-tracked filtering, estimated token budgeting, automatic secret redaction, and Markdown/XML export.

```text
$ ctxslice ./src --stats
ctxslice v0.2.0 — 4 file(s), ~1,240 estimated tokens (heuristic)
  ~512 tok   148 lines  ctxslice/packer.py
  ~310 tok    98 lines  ctxslice/cli.py
```

[Repository](https://github.com/bidarx/ctxslice) &nbsp;·&nbsp; [Documentation](https://bidarx.github.io/ctxslice/) &nbsp;·&nbsp; [Release v0.2.0](https://github.com/bidarx/ctxslice/releases/tag/v0.2.0) &nbsp;&nbsp; [![ctxslice CI](https://github.com/bidarx/ctxslice/actions/workflows/ci.yml/badge.svg)](https://github.com/bidarx/ctxslice/actions/workflows/ci.yml)

<br>

#### INDEX `03` — `06`

| # | Project | Description | Stack / Release | Links &amp; Status |
|---|---|---|---|---|
| `03` | <img src="assets/logos/envsieve.svg" width="20" height="20" alt="envsieve symbol" valign="middle">&nbsp; **[envsieve](https://github.com/bidarx/envsieve)** | `.env` syntax linter, secret-free `.env.example` syncer, git pre-commit hook, and SARIF 2.1.0 secret scanner. | Python · `v0.2.0` | [Docs](https://bidarx.github.io/envsieve/) · [Release](https://github.com/bidarx/envsieve/releases/tag/v0.2.0)<br>[![CI](https://github.com/bidarx/envsieve/actions/workflows/ci.yml/badge.svg)](https://github.com/bidarx/envsieve/actions/workflows/ci.yml) |
| `04` | <img src="assets/logos/polygauge.svg" width="20" height="20" alt="polygauge symbol" valign="middle">&nbsp; **[polygauge](https://github.com/bidarx/polygauge)** | Pure-Python `.glb`, `.gltf`, and `.obj` inspector and game-ready budget auditor with mobile, web, and desktop presets. | Python · `v0.2.0` | [Docs &amp; Live Demo](https://bidarx.github.io/polygauge/) · [Release](https://github.com/bidarx/polygauge/releases/tag/v0.2.0)<br>[![CI](https://github.com/bidarx/polygauge/actions/workflows/ci.yml/badge.svg)](https://github.com/bidarx/polygauge/actions/workflows/ci.yml) |
| `05` | <img src="assets/logos/cuevet.svg" width="20" height="20" alt="cuevet symbol" valign="middle">&nbsp; **[cuevet](https://github.com/bidarx/cuevet)** | `.srt`/`.vtt` subtitle linter, encoding-aware batch converter with universal Unicode and UTF-8 support, FPS shifter, and overlap fixer. | Python · `v0.2.0` | [Docs &amp; Live Demo](https://bidarx.github.io/cuevet/) · [Release](https://github.com/bidarx/cuevet/releases/tag/v0.2.0)<br>[![CI](https://github.com/bidarx/cuevet/actions/workflows/ci.yml/badge.svg)](https://github.com/bidarx/cuevet/actions/workflows/ci.yml) |
| `06` | <img src="assets/logos/video-trimmer.svg" width="20" height="20" alt="Windows Video Trimmer symbol" valign="middle">&nbsp; **[Windows Video Trimmer](https://github.com/bidarx/windows-rightclick-video-trimmer)** | Lightweight Windows Explorer context-menu utility for fast local video trimming without launching a full editor. | C# · `main` | [Repository](https://github.com/bidarx/windows-rightclick-video-trimmer) · [Docs](https://github.com/bidarx/windows-rightclick-video-trimmer#readme) |

---

### EXPERTISE

**SOFTWARE &amp; AI**  
Python, C#, AI tooling, developer utilities

**REAL-TIME &amp; 3D**  
Blender, game development, asset pipelines

**VISUAL EFFECTS &amp; MEDIA**  
After Effects, visual effects, media processing
