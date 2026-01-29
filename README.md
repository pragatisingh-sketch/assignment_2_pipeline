# 🚀 A Data Pipeline Project in Python (ETL Pipeline)

This project demonstrates a **complete ETL (Extract, Transform, Load) data pipeline** built using Python.  
It extracts user data from a public API, processes and validates it, loads it into a SQLite database, and finally generates meaningful business insights.

---

## 🧾 Table of Contents

1. [Overview](#overview)  
2. [Features](#features)  
3. [Data Source](#data-source)  
4. [Installation](#installation)  
5. [Project Structure](#project-structure)  
6. [ETL Flowchart](#etl-flowchart)  
7. [Script-wise Flowcharts](#script-wise-flowcharts)  
8. [Usage](#usage)  
9. [Script Responsibility Table](#script-responsibility-table)  
10. [Database Schema](#database-schema)  
11. [Dependencies](#dependencies)  
12. [Final Outcome](#final-outcome)  
13. [Contact](#contact)  

---

## 📌 Overview

This project is a **Python-based data engineering pipeline** that follows the standard **ETL process**:

- **Extract** data from a REST API  
- **Transform & validate** raw data  
- **Load** data into a SQLite database  
- **Analyze** data using SQL  

This project demonstrates real-world **data pipeline engineering concepts** such as API integration, logging, validation, database design, and analytics.

---

## 🔍 Features

- REST API data extraction  
- CSV-based staging layer  
- SQLite persistent storage  
- Logging for monitoring pipeline execution  
- SQL-based business insights  
- Modular and scalable pipeline design  

---

## 🌐 Data Source

Public REST API used:

```

[https://jsonplaceholder.typicode.com/users](https://jsonplaceholder.typicode.com/users)

````

### Data Fields Retrieved

| Field | Description |
|-----|------------|
| `id` | User ID |
| `name` | User full name |
| `email` | Email address |
| `address.city` | City |
| `address.zipcode` | Zipcode |
| `company.name` | Company name |

---

## 🛠️ Installation

### 1️⃣ Clone the repository

```bash
git clone https://github.com/pragatisingh-sketch/assignment_2_pipeline.git
cd assignment_2_pipeline
````

### 2️⃣ (Optional) Virtual environment

```bash
python -m venv .venv
source .venv/bin/activate      # Linux / Mac
.venv\Scripts\activate         # Windows
```

### 3️⃣ Install dependencies

```bash
pip install -r requirements.txt
```

---

## 🗂️ Project Structure

```
assignment_2_pipeline/
├── extract.py            # API data extraction
├── load.py               # Database loading
├── insight.py            # Business analytics
├── users_raw.csv         # Raw extracted data
├── users_validated.csv   # Cleaned data
├── users.db              # SQLite database
├── pipeline.log          # Execution logs
└── README.md             # Documentation
```

---

## 🔄 ETL Flowchart

```mermaid
flowchart TD
    A[Start Pipeline]
    A --> B[Extract Data from API]
    B --> C[Save Raw Data to CSV]
    C --> D[Validate & Transform Data]
    D --> E[Load into SQLite Database]
    E --> F[Run SQL Queries]
    F --> G[Generate Insights]
    G --> H[End Pipeline]
```

---

## 🔁 Script-wise Flowcharts

### 📥 extract.py Flow

```mermaid
flowchart TD
    A[Start extract.py]
    A --> B[Send API Request]
    B --> C{Response OK?}
    C -- No --> D[Log Error]
    C -- Yes --> E[Convert JSON to DataFrame]
    E --> F[Save users_raw.csv]
    F --> G[Log Success]
    G --> H[End]
```

---

### 📦 load.py Flow

```mermaid
flowchart TD
    A[Start load.py]
    A --> B[Read users_validated.csv]
    B --> C[Create SQLite DB]
    C --> D[Create users table]
    D --> E[Insert Records]
    E --> F[Commit Transaction]
    F --> G[End]
```

---

### 📊 insight.py Flow

```mermaid
flowchart TD
    A[Start insight.py]
    A --> B[Connect to SQLite DB]
    B --> C[Execute SQL Queries]
    C --> D[Print Insights]
    D --> E[End]
```

---

## 🧠 Usage

### Step 1️⃣ Extract Data

```bash
python extract.py
```

Creates:

* `users_raw.csv`
* Logs in `pipeline.log`

---

### Step 2️⃣ Load Data

```bash
python load.py
```

Creates:

* `users.db`
* `users` table

---

### Step 3️⃣ Generate Insights

```bash
python insight.py
```

Displays analytics in terminal.

---

## 📋 Script Responsibility Table

| Script         | ETL Stage | Responsibility                    |
| -------------- | --------- | --------------------------------- |
| `extract.py`   | Extract   | Fetch API data & store raw CSV    |
| `load.py`      | Load      | Insert validated data into SQLite |
| `insight.py`   | Analyze   | Generate business insights        |
| `pipeline.log` | Monitor   | Track execution & errors          |

---

## 🗃️ Database Schema

```sql
CREATE TABLE users (
    user_id INTEGER PRIMARY KEY,
    name TEXT,
    email TEXT,
    city TEXT,
    zipcode TEXT,
    company TEXT
);
```

---

## 📦 Dependencies

| Library    | Purpose         |
| ---------- | --------------- |
| `requests` | API calls       |
| `pandas`   | Data processing |
| `sqlite3`  | Database        |
| `logging`  | Monitoring      |

---

## ✅ Final Outcome

This project delivers:

* Clean structured datasets
* SQLite-based persistent storage
* SQL-driven business insights
* A reusable ETL pipeline template

**Output File:**
[https://drive.google.com/file/d/1I-2IgpGZnJtXhXgJdxb6IwCyTpwM6Bms/view?usp=sharing](https://drive.google.com/file/d/1I-2IgpGZnJtXhXgJdxb6IwCyTpwM6Bms/view?usp=sharing)

---

## ✉️ Contact

Created by **Pragati Singh**
GitHub: [https://github.com/pragatisingh-sketch](https://github.com/pragatisingh-sketch)

---
