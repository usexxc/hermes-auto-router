# 🦾 Hermes Auto-Router
> The Smart Intent-Based Skill Dispatcher for Hermes Agent.

Auto-Router is a meta-skill that turns your Hermes Agent into a context-aware powerhouse. It automatically detects user intent and injects compressed rules from your **entire local skill library** into the conversation context.

## 🚀 Why you need this
- **No More Manual Loading:** Stop typing `skill_view(name="...")` for every task.
- **Context Efficient:** Uses compressed "rules" instead of full skill files, saving 90%+ tokens.
- **Always Relevant:** It knows what skills you have and loads them only when needed.

## 🛠 Installation

1. **Install the skill:**
   ```bash
   hermes skills install https://github.com/YOUR_USERNAME/hermes-auto-router
   ```

2. **Sync your local skills:**
   ```bash
   cd ~/.hermes/skills/auto-router
   python3 scripts/sync.py
   ```

3. **Preload it in your config:**
   Add `auto-router` to your `preload` list in `~/.hermes/config.yaml`:
   ```yaml
   skills:
     preload:
       - auto-router
   ```

## 🧠 How it works
The `sync.py` script scans your `~/.hermes/skills` folder and generates a compressed `.rules` file for every `SKILL.md` it finds. When you interact with Hermes, the router identifies keywords in your prompt and injects the relevant rules into the system context.

## 🤝 Contributing
Feel free to open issues or PRs to improve the intent detection logic!

---
Created by Nazril & Hermes Agent.