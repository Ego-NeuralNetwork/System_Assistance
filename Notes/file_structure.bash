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