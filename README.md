# 🧠 HR Analytics – Employee Attrition & Performance

![Attrition Overview](outputs/plots/attrition_rate_bar.png)

_Analyzing workforce patterns and predicting employee attrition using Python, Pandas, and Seaborn to support HR decision-making and improve employee retention._

---

## 📑 Table of Contents
- <a href="#overview">Overview</a>
- <a href="#business-problem">Business Problem</a>
- <a href="#dataset">Dataset</a>
- <a href="#tools-technologies">Tools & Technologies</a>
- <a href="#project-structure">Project Structure</a>
- <a href="#data-cleaning">Data Cleaning & Preparation</a>
- <a href="#eda">Exploratory Data Analysis (EDA)</a>
- <a href="#key-insights">Key Insights</a>
- <a href="#outputs">Dashboard / Outputs</a>
- <a href="#how-to-run">How to Run This Project</a>
- <a href="#results">Results & Conclusion</a>
- <a href="#future-work">Future Work</a>
- <a href="#author">Author & Contact</a>

---

## <a class="anchor" id="overview"></a>📘 Overview
Employee attrition is one of the key challenges faced by organizations, directly affecting productivity and profitability.  
This project explores the **IBM HR dataset** to analyze employee demographics, job satisfaction, salary, and other factors contributing to attrition.  
Through data-driven exploration and visual storytelling, this analysis provides actionable insights to help HR teams improve retention strategies.

---

## <a class="anchor" id="business-problem"></a>❓ Business Problem
The HR department seeks to understand:
- Why employees leave the organization.
- What demographic, satisfaction, or compensation factors influence attrition.
- How predictive insights can support better retention policies.

**Goal:** Identify major drivers behind attrition and uncover trends across departments, job roles, and salary levels.

---

## <a class="anchor" id="dataset"></a>🧾 Dataset
| Feature | Description |
|----------|--------------|
| **Source** | IBM HR Analytics Employee Attrition Dataset |
| **Records** | 1,470 Employees |
| **Target Variable** | `Attrition` (Yes / No) |
| **Key Columns** | Age, Department, JobRole, MonthlyIncome, JobSatisfaction, WorkLifeBalance, EnvironmentSatisfaction |
| **Format** | CSV (Structured Data) |

---

## <a class="anchor" id="tools-technologies"></a>🧰 Tools & Technologies
| Category | Tools / Libraries |
|-----------|------------------|
| **Language** | Python |
| **IDE** | Jupyter Notebook |
| **Libraries** | Pandas, NumPy, Matplotlib, Seaborn |
| **Techniques** | Data Cleaning, EDA, Visualization, Correlation Analysis |

---

## <a class="anchor" id="project-structure"></a>📂 Project Structure
HR-Analytics-Employee-Attrition/
│── data/
│ └── IBM_HR_Employee_Attrition.csv
│── notebooks/
│ └── HR_Attrition_Analysis.ipynb
│── outputs/
│ ├── attrition_summary_stats.csv
│ ├── attrition_group_summary.csv
│ └── plots/
│ ├── attrition_rate_bar.png
│ ├── age_distribution.png
│ ├── attrition_by_department.png
│ └── attrition_by_jobrole.png
│── requirements.txt
│── README.md


---

## <a class="anchor" id="data-cleaning"></a>🧹 Data Cleaning & Preparation
- Verified missing values and handled them appropriately.  
- Converted categorical variables into suitable formats.  
- Standardized column names and validated numeric fields.  
- Ensured data consistency for visualization and grouping.

---

## <a class="anchor" id="eda"></a>📊 Exploratory Data Analysis (EDA)
Performed detailed **statistical and visual exploration** to identify trends in attrition:

- Attrition by Age and Department  
- Correlation between Salary and Attrition  
- Distribution of Satisfaction Levels  
- Attrition vs. Years at Company  
- Relationship between Work-Life Balance and Job Role  

_Visualized insights using Seaborn heatmaps, bar plots, and distribution plots._

---

## <a class="anchor" id="key-insights"></a>💡 Key Insights
| Category | Finding |
|-----------|----------|
| 💼 **Attrition Rate** | ~16% of total employees left the company |
| 👩‍💼 **Department Impact** | Highest attrition in Sales & HR departments |
| 🕒 **Age Factor** | Employees under 30 show higher turnover tendency |
| 💰 **Compensation** | Lower salary brackets correlate with higher attrition |
| 😊 **Satisfaction** | Low Job & Environment Satisfaction increase attrition risk |

---

## <a class="anchor" id="outputs"></a>📈 Dashboard / Outputs
All results were generated from the dataset using Python visualization libraries.

| Output File | Description |
|--------------|-------------|
| `attrition_rate_bar.png` | Overall Attrition Rate by Department |
| `age_distribution.png` | Age Distribution across Employees |
| `attrition_by_jobrole.png` | Attrition vs. Job Roles |
| `attrition_group_summary.csv` | Summary Statistics per Category |

---

## <a class="anchor" id="how-to-run"></a>🚀 How to Run This Project
```bash
# 1️⃣ Clone this repository
git clone https://github.com/<your-username>/HR-Analytics-Employee-Attrition.git

# 2️⃣ Navigate to project folder
cd HR-Analytics-Employee-Attrition

# 3️⃣ Install dependencies
pip install -r requirements.txt

# 4️⃣ Launch Jupyter Notebook
jupyter notebook notebooks/HR_Attrition_Analysis.ipynb
<a class="anchor" id="results"></a>🏁 Results & Conclusion
✅ Identified demographic and satisfaction patterns contributing to attrition.
✅ Attrition concentrated in younger, lower-paid employees with low satisfaction.
✅ HR can use these findings to design targeted retention programs and reduce turnover effectively.

<a class="anchor" id="future-work"></a>🔮 Future Work
Build a Machine Learning Model (e.g., Logistic Regression / Random Forest) to predict attrition probability.

Create a Power BI / Tableau Dashboard for interactive HR insights.

Integrate employee feedback sentiment to complement structured data.

<a class="anchor" id="author"></a>👨‍💻 Author & Contact
Mohd Atikur Rehman
Aspiring Data Analyst | Excel • SQL • Python • Power BI • Machine Learning

📫 Connect With Me

LinkedIn- https://www.linkedin.com/in/atikurrehman-dataanalyst/

GitHub - https://github.com/FierceSpartan7

