# 🧠 Local System Assistant

A **modular, offline-first system assistant** designed to automate basic tasks, intelligently route commands, and evolve through user feedback.  
Built for **clarity, control, and extensibility** — hackathon-ready but production-minded.

> ⚠️ **Note:** A floating Assistance Window with hotkey-triggered voice input and system info is planned for future releases.

---

## 🚀 Features

- 🔗 **Task Automation**: App launching, file cleaning, system status reporting  
- 🧠 **ML Routing**: Intent classification with retraining hooks  
- 📝 **Feedback Loop**: Logs corrections for continuous improvement  
- 📊 **Dashboard**: Streamlit UI for transparency and control  
- 🛡️ **Offline-First**: Runs locally, no cloud dependencies  

---

## 🧱 Architecture

```
main.py
  ↓
  core/router.py → agents/*
          ↘ core/classifier.py
          ↘ core/feedback.py → data/feedback_log.csv
          ↘ ui/dashboard.py (Streamlit UI)
```

---

## 🗂️ Modules

| Module                     | Description |
|----------------------------|-------------|
| `agents/app_launcher.py`   | Opens apps like VS Code, Chrome, etc. |
| `agents/file_cleaner.py`   | Cleans Downloads or temp folders |
| `agents/system_status.py`  | Reports CPU, RAM, battery usage |
| `agents/script_runner.py`  | Executes local Python or shell scripts |

---

## 🧠 ML Routing

- **Classifier**: `scikit-learn` model trained on command examples  
- **Retraining**: Triggered manually or via feedback loop (`core/retrain.py`)  
- **Explainability**: Dashboard displays routing decisions  

---

## 📊 Dashboard

Launch the dashboard:

```bash
streamlit run ui/dashboard.py
```

It provides:  
- Routing decision explanations  
- Feedback history  
- Command usage stats  

---

## 🔁 Feedback Loop

- ✅ Logs user corrections in `data/feedback_log.csv`  
- 🔄 Supports retraining via `core/retrain.py`  

---

## ⚙️ Autostart (Windows)

To start the assistant automatically on boot:  
- Place `startup/autostart.bat` in `shell:startup`, **or**  
- Use Task Scheduler for more control  

---

## 🛡️ Requirements

- Python 3.9+  
- Dependencies:  
  - `streamlit`  
  - `scikit-learn`  
  - `psutil`  
  - `pandas`  
  - `pyyaml`  

Install with:

```bash
pip install -r requirements.txt
```

---

## 🧪 Status

- ✅ MVP in progress  
- 🔄 Feedback loop scaffolding ready  
- 📊 Dashboard integration underway  
- 🟡 **Floating Assistance Window planned**  

---

## 📂 File Structure

```bash
system-assistant/
├── README.md
├── main.py                     # Entry point for the assistant
├── config/
│   └── agent_registry.yaml     # Defines available agents/modules
├── core/
│   ├── router.py               # Routes commands to modules
│   ├── classifier.py           # ML or rule-based intent classifier
│   ├── feedback.py             # Logs feedback and corrections
│   └── retrain.py              # Handles retraining logic
├── agents/
│   ├── app_launcher.py         # Launches apps
│   ├── file_cleaner.py         # Cleans folders
│   ├── system_status.py        # Reports CPU, RAM, etc.
│   └── script_runner.py        # Runs local scripts
├── ui/
│   └── dashboard.py            # Streamlit dashboard for control
├── data/
│   ├── feedback_log.csv        # Stores user feedback
│   └── command_history.csv     # Tracks command usage
├── models/
│   └── intent_model.pkl        # Serialized classifier
├── utils/
│   └── helpers.py              # Shared utility functions
└── startup/
    └── autostart.bat           # Optional: autostart script for Windows
```

---

## 🛠️ Built With

- Python  
- scikit-learn  
- Streamlit  
- psutil  

---

## 📌 Roadmap

- [ ] Expand command dataset for classifier  
- [ ] Add voice input module  
- [ ] Implement Floating Assistance Window (hotkey, sound bar, system info)  
- [ ] Support cross-platform autostart (Linux, macOS)  
- [ ] Enhance dashboard with charts and metrics  

---

## 🤝 Contributing

PRs are welcome! For major changes, please open an issue first to discuss what you’d like to add.  

---

## 📜 License

MIT License © 2025

