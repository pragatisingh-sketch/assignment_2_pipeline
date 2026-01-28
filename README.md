
# **A Data Pipeline Project in Python (ETL Pipeline)**

This project demonstrates a **complete ETL (Extract, Transform, Load) data pipeline** built using Python.
It extracts user data from a public API, processes and validates it, loads it into a SQLite database, and finally generates meaningful business insights.

---

## 🧾 Table of Contents

1. [Overview](#overview)
2. [Features](#features)
3. [Data Source](#data-source)
4. [Installation](#installation)
5. [Project Structure](#project-structure)
6. [Pipeline Flowchart](#pipeline-flowchart)
7. [Usage](#usage)
8. [Explanation of Each Script](#explanation-of-each-script)
9. [Database Schema](#database-schema)
10. [Dependencies](#dependencies)
11. [Final Outcome](#final-outcome)
12. [Contact](#contact)

---

## 📌 Overview

This project is a **Python-based data engineering pipeline** that follows the **ETL process**:

* **Extract** user data from an external REST API
* **Transform & validate** the data into a structured format
* **Load** the processed data into a SQLite database
* **Analyze** the data to generate business insights

The goal of this project is to practice **real-world data pipeline concepts** such as API integration, logging, database operations, and analytics.

---

## 🔍 Features

* API-based data extraction
* CSV-based intermediate storage
* SQLite database integration
* Logging for monitoring pipeline execution
* Business insight generation using SQL
* Modular & production-style Python scripts

---

## 🌐 Data Source

The project uses a public REST API:

```
https://jsonplaceholder.typicode.com/users
```

The API provides sample user data including:

* User ID
* Name
* Email
* Address (City, Zipcode)
* Company information

---

## 🚀 Installation

### 1️⃣ Clone the repository


git clone https://github.com/pragatisingh-sketch/assignment_2_pipeline.git
cd assignment_2_pipeline



### 3️⃣ Install dependencies

```bash
pip install -r requirements.txt
```


## 🗂️ Project Structure

```
assignment_2_pipeline/
├── .venv/                # Python virtual environment
├── extract.py            # Extract data from API
├── load.py               # Load data into SQLite database
├── insight.py            # Generate business insights
├── users_raw.csv         # Raw extracted API data
├── users_validated.csv   # Cleaned & validated data
├── users.db              # SQLite database
├── pipeline.log          # Pipeline execution logs
└── README.md             # Project documentation
```

---

## 🔄 Pipeline Flowchart

---

## 🧠 Usage

### Step 1️⃣ Extract data

```bash
python extract.py
```

Creates:

* `users_raw.csv`
* Logs extraction process in `pipeline.log`

---

### Step 2️⃣ Load data into SQLite

```bash
python load.py
```

Creates:

* `users.db`
* `users` table inside SQLite

---

### Step 3️⃣ Run insights

```bash
python insight.py
```

Prints business insights directly in the terminal.

---

## 🧩 Explanation of Each Script

---

### 📥 `extract.py` — Data Extraction

* Sends GET request to the API
* Handles API errors safely
* Converts JSON response to Pandas DataFrame
* Stores raw data in `users_raw.csv`
* Uses logging for traceability

**Concepts used:**

* API integration
* Error handling
* Logging
* Data extraction

---

### 📦 `load.py` — Data Loading

* Reads `users_validated.csv`
* Creates SQLite database and table
* Inserts records using SQL
* Avoids duplicate entries using `INSERT OR IGNORE`

**Concepts used:**

* SQLite database
* SQL table creation
* Data loading
* Transaction handling

---

### 📊 `insight.py` — Business Insights

Generates analytics using SQL queries:

* Total number of users
* Users grouped by city
* Users associated with companies
* Email domain distribution

This demonstrates **how raw data becomes business intelligence**.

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

The project uses the following Python libraries:

* `requests`
* `pandas`
* `sqlite3` (built-in)
* `logging` (built-in)

---

## ✅ Final Outcome

This pipeline produces:

* Clean and structured user data
* A persistent SQLite database
* Actionable business insights
* A reusable ETL framework

This project can be extended for:

* Dashboards
* ERP systems
* Data warehouses
* Real-time pipelines
Output Link --
https://drive.google.com/file/d/1I-2IgpGZnJtXhXgJdxb6IwCyTpwM6Bms/view?usp=sharing

---

## ✉️ Contact

Created by **Pragati Singh**
GitHub: [https://github.com/pragatisingh-sketch](https://github.com/pragatisingh-sketch)

---

If you want, next I can:

* ✔️ Align this README exactly to **college submission format**
* ✔️ Add **screenshots section**
* ✔️ Create **requirements.txt**
* ✔️ Explain this project orally for **viva / interview**

Just tell me 💪
