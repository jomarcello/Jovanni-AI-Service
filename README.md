# Jovanni AI Service 🚀

**Jovanni AI Service** is an advanced, agentic AI system designed to automate and optimize cold email outreach campaigns. Built on a robust 3-layer architecture, it leverages the **Instantly.ai API** to autonomously manage, review, and improve email marketing performance.

## 🌟 Capabilities

This service powers AI agents that can:

*   **Manage Campaigns**: Create, configure, and launch complex outreach campaigns.
*   **Review Performance**: Analyze real-time analytics (Open Rates, Reply Rates) against defined KPIs.
*   **Optimize Results**: Automatically diagnose underperformance and suggest improvements (e.g., A/B testing subject lines for low open rates).

## 🏗️ Architecture

The system follows a strict **3-Layer Architecture** to ensure reliability and scalability:

1.  **Layer 1: Directive (Intent)** 📜
    *   Located in `directives/`.
    *   SOPs (Standard Operating Procedures) in Markdown that define *what* needs to be done.
    *   Acts as the instruction set for the AI Agent (Orchestrator).

2.  **Layer 2: Orchestration (Decision)** 🧠
    *   The AI Agent (You/LLM) acts as the glue.
    *   It reads Directives, decides which Tools to use, handles logic, and updates Directives based on learnings.

3.  **Layer 3: Execution (Action)** ⚡
    *   Located in `execution/`.
    *   Deterministic Python scripts that handle the actual API calls and data processing.
    *   Ensures reliable, repeatable results.

## 📂 Project Structure

```text
.
├── directives/                 # SOPs for Agents
│   ├── manage_campaign.md      # How to create campaigns
│   ├── review_campaign.md      # How to analyze stats
│   └── optimize_campaign.md    # How to fix issues
├── execution/                  # Python Tools
│   ├── instantly_api.py        # Wrapper for Instantly API
│   └── verify_connection.py    # Connection tester
├── .env                        # Secrets (Git-ignored)
├── AGENTS.md                   # System prompts & Architecture rules
└── README.md                   # Project documentation
```

## 🛠️ Setup & Installation

### Prerequisites
*   Python 3.8+
*   An [Instantly.ai](https://instantly.ai/) account with API access.

### 1. Clone the Repository
```bash
git clone https://github.com/jomarcello/Jovanni-AI-Service.git
cd Jovanni-AI-Service
```

### 2. Install Dependencies
```bash
pip install requests python-dotenv
```

### 3. Configure Environment
Create a `.env` file in the root directory and add your Instantly API key:
```bash
INSTANTLY_API_KEY=your_api_key_here
```

### 4. Verify Connection
Run the verification script to ensure everything is connected:
```bash
python3 execution/verify_instantly_connection.py
```

## 🤖 Usage Guide

### For AI Agents
Agents interacting with this repo should read `AGENTS.md` first to understand the operating principles. Then, they should follow the `directives/*.md` files to perform tasks.

### Manual Execution
You can also run the Python scripts directly for testing:

**Check Analytics:**
```python
from execution.instantly_api import get_analytics
print(get_analytics(campaign_id="your_id"))
```

## 🤝 Contributing
1.  Fork the repo.
2.  Create your feature branch (`git checkout -b feature/amazing-agent`).
3.  Commit your changes.
4.  Push to the branch.
5.  Open a Pull Request.

---
*Built by Jovanni AI Service Team*
