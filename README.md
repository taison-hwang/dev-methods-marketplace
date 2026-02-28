# Dev Methods Marketplace

> Development methodologies for AI-assisted software engineering — Claude Code Plugin Marketplace
>
> A curated collection of methodology plugins, starting with VibeCMMI.

## 🚀 Quick Start (3 Steps)

### Step 1: Add the marketplace
```bash
# In Claude Code
/plugin marketplace add YOUR_GITHUB_USERNAME/dev-methods-marketplace
```

### Step 2: Install the plugin
```bash
/plugin install vibecmmi@dev-methods-marketplace
```

### Step 3: Initialize your project
```bash
/vibecmmi-init
```

That's it! Say "Add user authentication" and the VibeCMMI workflow starts automatically.

---

## 📦 Available Plugins

### vibecmmi (v1.1.0)
A lightweight CMMI-inspired framework reimagined for AI-assisted development.

| Component | Count | Contents |
|-----------|-------|----------|
| Agents | 9 | Planner, Spec Writer, Architect, Developer, Tester, Security Auditor, Reviewer, Metrics, Deployer |
| Skills | 5 | Baseline Gate, ADR, VER, VAL, CAR |
| Commands | 3 | `/vibecmmi-init`, `/vibecmmi-status`, `/vibecmmi-implement` |
| Hooks | 4 | Contract protection, commit format, baseline verification, metrics logging |
| Templates | 8 | CLAUDE.md, SCOPE.md, CONVENTIONS.md, Spec, ADR, Risk Register, etc. |

---

## 🔧 Marketplace Management

```bash
# List marketplaces
/plugin marketplace list

# Update (pull latest versions)
/plugin marketplace update dev-methods-marketplace

# Remove marketplace
/plugin marketplace remove dev-methods-marketplace

# Uninstall plugin
/plugin uninstall vibecmmi@dev-methods-marketplace
```

---

## 📋 Prerequisites

- Claude Code installed and running
- Node.js (for project build/test)
- Git

### Enable Agent Teams (optional)
For parallel FE+BE implementation:
```json
// .claude/settings.json
{
  "env": {
    "CLAUDE_CODE_EXPERIMENTAL_AGENT_TEAMS": "1"
  }
}
```

---

## 🗂️ Marketplace Structure

```
dev-methods-marketplace/
├── .claude-plugin/
│   └── marketplace.json          ← Marketplace catalog
├── plugins/
│   └── vibecmmi/                 ← VibeCMMI plugin
│       ├── .claude-plugin/
│       │   └── plugin.json
│       ├── agents/               ← 9 agent definitions
│       ├── skills/               ← 5 skills
│       ├── commands/             ← 3 slash commands
│       ├── hooks/                ← Hook configuration
│       ├── scripts/              ← Hook scripts
│       ├── templates/            ← Project templates
│       └── README.md
└── README.md                     ← This file
```

### Project Structure After Install (`/vibecmmi-init`)

```
my-project/
├── CLAUDE.md                     ← VibeCMMI section auto-added
├── .vibecmmi/                    ← All methodology files stored here
│   ├── SCOPE.md
│   ├── CONVENTIONS.md
│   ├── contracts/*.ts
│   └── docs/
│       ├── architecture.md
│       ├── specs/, adr/, car/, metrics/
│       └── ...
├── src/
└── tests/
```

---

## 📝 License

MIT

---

*VibeCMMI v1.1 — "The methodology guides the agents, the agents execute the methodology"*
