 # 🧾 Hotel Booking Cancellation Analysis | Python & Power BI 
    
_Analyzing hotel booking data to identify cancellation drivers, pricing behavior, and high-risk customer segments using Python and Power BI._

---

## 📌 Table of Contents

- <a href="#overview">Overview</a>
- <a href="#business-problem">Business Problem</a>
- <a href="#dataset">Dataset</a>
- <a href="#tools--technologies">Tools & Technologies</a>
- <a href="#project-structure">Project Structure</a>
- <a href="#data-cleaning--preparation">Data Cleaning & Preparation</a>
- <a href="#exploratory-data-analysis-eda">Exploratory Data Analysis (EDA)</a>
- <a href="#research-questions--key-findings">Research Questions & Key Findings</a>
- <a href="#dashboard">Dashboard</a>
- <a href="#how-to-run-this-project">How to Run This Project</a>
- <a href="#final-recommendations">Final Recommendations</a>
- <a href="#key-insights">Key Insights</a>
- <a href="#author--contact">Author & Contact</a>

---  
    
<h2><a class=\"anchor\" id=\"overview\"></a>Overview</h2>

- Hotel booking cancellations negatively affect revenue, occupancy planning, and operational efficiency.
This project analyzes historical hotel booking data to uncover patterns behind cancellations, pricing trends, and market segment risks, enabling hotel management to take data-driven actions.

- The project demonstrates an end-to-end data analytics workflow:
Data Cleaning → Analysis → Insights → Interactive Dashboard.
<h2><a class=\"anchor\" id=\"business-problem\"></a>Business Problem</h2>

- A hotel chain is facing a high volume of booking cancellations, leading to:
- Revenue loss
- Poor demand forecasting
- Inefficient room utilization
- Management wants to understand:
- Which hotel types experience higher cancellations
- Which market segments cancel the most
- Whether pricing (ADR) influences cancellations
- How cancellations change over time
- <h3>Key Business Questions</h3>
  
- What is the overall cancellation rate?
- Do City Hotels or Resort Hotels have higher cancellations?
- Which market segments contribute most to cancellations?
- Is there a relationship between Average Daily Rate (ADR) and cancellations?
- How do pricing and cancellation trends vary over time?

<h2><a class=\"anchor\" id=\"dataset\"></a>Dataset</h2>

- CSV file located in `/data/` folder
<h2><a class=\"anchor\" id=\"tools--technologies\"></a>Tools & Technologies</h2>

- Python (Pandas, Matplotlib)
- Power BI (Interactive Visualizations)
- GitHub
- CSV Dataset

<h2><a class=\"anchor\" id=\"project-structure\"></a>Project Structure</h2>

```
hotel-booking-cancellation-analysis/
│
├── data
│   └── hotel_booking_cleaned.csv
|
├── Scripts
|      └── hotel_booking_analysis.py
|
│
├── notebooks/               # Jupyter notebooks\n",
│   ├── hotel_booking_data_analysis.ipynb.ipynb
│
│
├── dashboard/               # Power BI dashboard file
│   └── hotel_booking_dashboard.pbix
└── README.md

```
---

<h2><a class=\"anchor\" id=\"data-cleaning--preparation\"></a>Data Cleaning & Preparation</h2>

- Removed duplicate record.
- Handled missing values.
- Dropped irrelevant and sensitive (PII) columns.
- Converted date columns to proper datetime format.
- Created derived features such as ADR bands.
- Prepared a clean dataset for Power BI reporting.

---

<h2><a class=\"anchor\" id=\"exploratory-data-analysis-eda\"></a>Exploratory Data Analysis (EDA)</h2>

- Cancellation rates by hotel type.
- Market segment–wise cancellation behavior.
- ADR distribution and pricing patterns.
- Time-based trends in pricing and cancellations.

---

<h2><a class=\"anchor\" id=\"research-questions--key-findings\"></a>Research Questions & Key Findings</h2>
    
1. City Hotels experience higher cancellation rates than Resort Hotels.
2. Online TA and Group segments contribute most to cancellations.
3. Higher ADR bookings are more prone to cancellation.
4. ADR shows seasonal variation, influencing booking behavior.

---

<h2><a class=\"anchor\" id=\"dashboard\"></a>Dashboard</h2>

- Power BI Dashboard shows:
- Overall cancellation KPIs. 
- Cancellation rate by hotel type and market segment.
- ADR trends over time.
- Interactive filters for deeper analysis.
![hotel-booking-cancellation-analysis]( dashboard/hotel_booking_dashboard.pbix)

<h2><a class=\"anchor\" id=\"how-to-run-this-project\"></a>How to Run This Project</h2>

1. Clone the repository:
```bash
git clone https://github.com/your-username/hotel-booking-cancellation-analysis.git\n",
```
2. Run the Python analysis script:
```bash
python hotel_booking_analysis.py
```
3. **Open the Power BI dashboard:***
    - Launch hotel_booking_dashboard.pbix
    - Explore insights using interactive visuals.
      
---

<h2><a class=\"anchor\" id=\"final-recommendations\"></a>Final Recommendations</h2>

- Apply stricter cancellation policies for high-risk segments.\n",
- Offer non-refundable or incentive-based pricing for high-ADR bookings.\n",
- Improve overbooking and forecasting strategies.\n",
- Use historical cancellation trends for better revenue management.\n",

---
<h2><a class=\"anchor\" id=\"key=insights\"></a>Key Insights</h2>

 This project highlights strong analytical thinking, business understanding, and tool proficiency, making it suitable for data analyst portfolio evaluation.
 
---

<h2><a class="anchor" id="author--contact"></a>Author & Contact</h2>

**Devika Shendge**  
Data Analyst  
📧 Email: devikashendge009@gmail.com.com  
🔗 [LinkedIn](https://www.linkedin.com/in/devika-shendge-0750183a1/)  
