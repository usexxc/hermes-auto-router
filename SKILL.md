---
name: auto-router
version: 4.0
description: Smart intent-based skill dispatcher. Automatically detects user needs and injects compressed rules from your local skill library.
---

# Auto-Router v4.0 (Universal)

This skill acts as a central brain for your Hermes Agent. It scans your installed skills, creates a compressed index, and automatically loads relevant guidance based on your prompt.

## Setup
To initialize or update your skill index, run:
```bash
python3 scripts/sync.py
```

## Features
- **Dynamic Routing:** Understands intent and maps it to your unique skill set.
- **Context Efficient:** Injects only essential rules (compressed) to save tokens.
- **Auto-Sync:** Keeps up with new skills you install.
- **Caveman Support:** Prioritizes brevity and efficiency.

## Usage
Simply install it and it will work in the background (if preloaded) or when mentioned.