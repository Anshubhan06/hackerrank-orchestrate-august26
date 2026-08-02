# AI Notification Router Agent

## Overview

This project is my solution for the **HackerRank Orchestrate Challenge**.

The objective of the project is to intelligently analyze incoming WhatsApp messages and determine the most appropriate notification action. The system processes structured contextual information such as user behavior, conversation type, business accounts, message history, and media metadata to generate explainable routing decisions.

For every incoming message, the system predicts:

- Notification Action (`notify`, `digest`, `mute`)
- Message Type
- Reason for the prediction
- Confidence Score
- Supporting Evidence Message IDs

---

# Features

- Intelligent message classification
- Context-aware notification routing
- User, group and business context retrieval
- Historical evidence retrieval
- Confidence score prediction
- Explainable AI decisions
- Modular Python architecture
- CSV-based prediction pipeline

---

# Project Structure

```
hackerrank-orchestrate-august26
│
├── code
│   ├── agent.py
│   ├── main.py
│   └── evaluation/
│
├── dataset
│   ├── messages.csv
│   ├── users.csv
│   ├── groups.csv
│   ├── group_members.csv
│   ├── business_accounts.csv
│   ├── user_business_history.csv
│   ├── message_history.csv
│   ├── message_events.csv
│   ├── images.csv
│   ├── voice_notes.csv
│   ├── daily_notification_summary.csv
│   └── media/
│
├── README.md
├── problem_statement.md
├── AGENTS.md
└── CLAUDE.md
```

---

# System Workflow

```
Incoming Message
        │
        ▼
Message Understanding
        │
        ▼
Context Retrieval
(User, Group, Business)
        │
        ▼
Historical Message Lookup
        │
        ▼
Message Classification
        │
        ▼
Decision Engine
        │
        ▼
Reason Generation
        │
        ▼
Confidence Estimation
        │
        ▼
Evidence Retrieval
        │
        ▼
output.csv
```

---

# Technologies Used

- Python
- Pandas

---

# Input

The system reads the provided datasets including:

- Messages
- Users
- Groups
- Group Members
- Business Accounts
- User Business History
- Message History
- Message Events
- Images
- Voice Notes
- Daily Notification Summary

---

# Output

The generated `output.csv` contains the following fields:

| Column               | Description                       |
| -------------------- | --------------------------------- |
| message_id           | Unique message identifier         |
| action               | notify / digest / mute            |
| message_type         | Predicted category                |
| reason               | Explanation for prediction        |
| confidence           | Confidence score                  |
| evidence_message_ids | Supporting historical message IDs |

---

# How to Run

Navigate to the project directory:

```bash
cd code
```

Install dependencies:

```bash
pip install pandas
```

Run the project:

```bash
python main.py
```

The program automatically generates:

```
output.csv
```

---

# Current Approach

The solution combines:

- Rule-based reasoning
- Context-aware decision making
- Historical message retrieval
- Business and user context analysis
- Confidence estimation
- Explainable predictions

---

# Future Improvements

- OCR for image messages
- Speech-to-text for voice notes
- Semantic search using embeddings
- Machine Learning based classification
- LLM-assisted reasoning
- FastAPI backend
- Web dashboard
- Docker deployment

---

# Author

**Anshubhan Singh**

B.Tech Computer Science Engineering

Artificial Intelligence & Machine Learning Enthusiast

GitHub: https://github.com/Anshubhan06

---

# License

This repository is intended for educational and competition purposes.
