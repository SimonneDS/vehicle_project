# 🚗 Used Vehicle Price Optimization: Data Analysis and Interactive Streamlit Application

## 🌟 Project Overview

This repository contains the Exploratory Data Analysis (EDA) and preprocessing methodology for a dataset of used vehicle listings. The primary goal is to **cleanse, transform, and analyze** the data to identify the key factors influencing used car prices.

The outcome is a **robust dataset** and the analytical foundation for developing an interactive web application using **Streamlit**, which will allow users to explore price distributions and value vehicles more accurately.

---

## 🛠️ Installation and Setup

To replicate the analysis and set up the environment, follow these steps.

### Prerequisites

You need **Python 3.8+** installed on your system.

### 1. Clone the Repository

```bash
git clone [YOUR-REPOSITORY-LINK-HERE]
cd [PROJECT-FOLDER]

2. Install Dependencies
Install all required libraries (pandas, numpy, plotly, and streamlit):

pip install pandas numpy plotly streamlit

3. Run the Analysis (EDA)
The complete analysis, including data cleaning and visualizations, is contained in the EDA.ipynb file.
jupyter notebook

Methodology: Smart Cleaning and Feature Engineering
The project implemented an advanced cleaning methodology to handle the high volume of missing values (NaN), prioritizing data conservation.

1. Advanced Imputation
Missing values were handled using a group-based median imputation strategy, followed by a marking scheme:

Feature,Imputation Logic,Final Handling
is_4wd,Logical Fill: NaN → 0 (No 4WD).,Converted to int.
paint_color,Categorical Fill: NaN → 'unknown'.,Remained object.
"model_year, cylinders, odometer",Median of relevant group (model or model_year/condition).,Any remaining NaNs are marked with -1; values are rounded and converted to Int64.

2. Key Feature Engineering
New, more predictive features were created:

manufacturer: Extracted from the model name.

age: Calculated as Current Year (2019) - model_year. This is a superior measure for modeling depreciation.

📊 Key Findings and Professional Conclusion
Price Distribution Analysis
The visualization using the Violin Plot confirmed that Vehicle Condition is the most significant categorical factor driving price:

Premium Categories ('new', 'like new'): Show a narrow, consistent price distribution in the upper range.

Intermediate Categories ('excellent', 'good'): Exhibit the highest price variability (widest distribution). This indicates that for valuation in these segments, prediction must rely heavily on continuous features like age and odometer.

Conclusion
The project architecture is optimized for price prediction. Condition will be used for initial data segmentation, and the Age and Odometer features will handle the precise valuation within each segment.

🚀 Streamlit Application
This project provides the analytical foundation for a web application where users can:

View the Price Distribution by Condition (Violin Plot).

Explore the Price vs. Age relationship (Scatter Plot).

(The code to launch the Streamlit application is typically in a separate app.py file.)