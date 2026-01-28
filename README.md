# Allan Automated: Brand Pulse Sentinel 🤖🚀

An autonomous **Agentic AI system** designed to monitor brand reputation in real-time. 

### 🌟 Key Features
*   **Autonomous Agent:** Decides between "Crisis" and "Advocacy" actions using a 0.8 confidence threshold.
*   **NLP Engine:** Uses a fine-tuned **RoBERTa Transformer** for high-accuracy sentiment detection.
*   **Production Ready:** Fully containerized with **Docker** and validated with **Pydantic**.
*   **Data Audit Trail:** Saves all detections to a **SQL database** for historical trend analysis.

### 🛠 Tech Stack
*   **Language:** Python 3.11
*   **AI:** HuggingFace Transformers (PyTorch)
*   **Data:** Pandas, Pydantic, SQLite
*   **Ops:** Docker, Git

### 🚀 Quick Start
1. Add your Reddit API keys to `.env`.
2. Run via Docker:
   ```bash
   docker build -t allan-sentinel .
   docker run allan-sentinel
   ```
