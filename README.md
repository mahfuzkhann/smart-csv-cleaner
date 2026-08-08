# 🧹 CSV Cleaner & Data Validator

A lightweight, automated web application built with **Python**, **Pandas**, and **Streamlit** that cleans messy CSV datasets, normalizes headers, removes duplicates, handles missing values, and validates email formats in real-time.

---

## ✨ Features

* **Header Normalization:** Converts column names to lowercase, replaces spaces with underscores (`_`), and strips special characters.
* **Whitespace Trimming:** Removes leading and trailing spaces from all string/text cells.
* **Duplicate Removal:** Identifies and drops duplicate rows automatically.
* **Missing Value Handling:** Fills empty cells with customizable default values (e.g., `N/A`).
* **Email Validation:** Scans email columns using Regex to flag invalid format entries.
* **Data Preview & Export:** Provides raw vs. cleaned data comparisons, a summary metric report, and instant CSV download functionality.

---

## 🛠️ Tech Stack

* **Language:** Python 3.14+
* **Framework:** [Streamlit](https://streamlit.io/)
* **Data Processing:** [Pandas](https://pandas.pydata.org/)
* **Version Control:** Git & GitHub

---

## 🚀 Getting Started Locally

To run this project on your local machine, follow these steps:

### Prerequisites

Ensure you have Python installed on your system.

### Installation

1. **Clone the repository:**
   ```bash
   git clone [https://github.com/mahfuzkhann/smart-csv-cleaner.git](https://github.com/mahfuzkhann/smart-csv-cleaner.git)
   cd smart-csv-cleanerS