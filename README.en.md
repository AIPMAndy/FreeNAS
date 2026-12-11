# FreeNAS — AI-Era NAS Playbook

**Store your data. Run your services. Connect your agents. Own your digital infrastructure.**

FreeNAS is an independent, open-source practical knowledge base for turning a NAS into a reliable private data center in the AI era — covering hardware planning, storage design, 3-2-1 backup and disaster recovery, security baselines, Docker self-hosting, AI Agent / MCP / Skill integration, GitHub + Mac + NAS code workflows, real-device testing on ZSpace Z2 Pro, and 100 practical use cases.

> **Disclaimer**: `FreeNAS` is the project name of this community handbook maintained by AIPMAndy. It is **not** the legacy FreeNAS operating system and is not affiliated with iXsystems, TrueNAS, Synology, QNAP, ZSpace, fnOS, UGREEN, or any hardware vendor.

## Quick Links

- **Live Documentation Site (Searchable)**: [https://aipmandy.github.io/FreeNAS/](https://aipmandy.github.io/FreeNAS/)
- [Full Chinese Handbook](README.md) (29 structured chapters + 8 platform guides)
- [7-Day Playbook](docs/27-seven-day-playbook.md)
- [AI-Era Architecture](docs/03-ai-era-architecture.md)
- [AI Agents, MCP & Skills with NAS](docs/08-ai-agent-nas.md)
- [GitHub, Mac & NAS Code Workflow](docs/09-github-mac-nas-workflow.md)
- [100 NAS Use Cases](docs/25-100-nas-plays.md)
- [Security Baseline & Recovery](docs/06-security.md)
- [Safe Git-to-NAS Archive Script](scripts/archive_git_to_nas.py)

## Core Principles

- **Separation of concerns**: Let the NAS store and serve data reliably; run heavy AI compute on capable Macs, workstations, or the cloud.
- **Least privilege for agents**: Never grant AI agents default full-disk delete, recycle-bin purge, or admin privileges.
- **Backup ≠ RAID**: Keep versioned, independent, off-site backups and regularly test actual recovery.
- **Evidence-first**: Clearly distinguish vendor specifications, verified hands-on measurements, inferences, and unverified steps.

## Build and Preview Locally

From the repository root, using Python 3:

```sh
python3 -m pip install -r requirements.txt
python3 scripts/build_site.py
python3 -m unittest discover -s tests -v
python3 -m http.server 8000 --directory dist
```

Open `http://localhost:8000/` to browse the generated site. The build reads the Markdown sources; edit those sources rather than generated HTML. Most handbook chapters are currently in Chinese. Hardware compatibility and performance depend on your actual equipment, network and software versions; do not treat unverified examples as measured results.

## Contributing

Read the [contribution guide](CONTRIBUTING.md) and [security policy](SECURITY.md) before submitting corrections or reproducible measurements. Do not include credentials, public IP addresses, serial numbers or private logs in public issues or pull requests.

## Maintainer & License

Maintained by **AI Chief Andy** ([metaver.vip](https://metaver.vip/) · [www.a6no1.cn](https://www.a6no1.cn/) · [GitHub @AIPMAndy](https://github.com/AIPMAndy) · [X @AIPMAndy](https://x.com/AIPMAndy) · WeChat: `AIPMAndy`, mention `FreeNAS`).

Optional [AI + IP and coaching services](https://metaver.vip/services). The handbook is free to read without contacting the maintainer.

Licensed under the [MIT License](LICENSE).
