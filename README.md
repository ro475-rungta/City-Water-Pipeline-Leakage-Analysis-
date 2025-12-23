# City-Water-Pipeline-Leakage-Analysis-

# Project Description

Water leakage in city pipelines causes significant water loss and operational inefficiencies.
This project analyzes daily water supply and consumption data using statistical techniques to identify potential pipeline leakage.

The project uses Z-score analysis to detect abnormal water loss and visualizes results using line plots.

# Objectives

Generate daily water supply and consumption data

Calculate daily water loss

Detect abnormal water loss using Z-score

Identify potential leakage days

Visualize water loss trends

# Technologies Used

Python

Libraries

pandas

numpy

matplotlib

scipy

# Dataset Information

Synthetic data is generated to simulate real city water pipeline data.

Columns Used
Column Name	Description
Day	Day number (1–30)
Water_Supplied (MLD)	Daily water supplied
Water_Consumed (MLD)	Daily water consumed
Water_Loss (MLD)	Difference between supply and consumption
Z_Score	Statistical anomaly indicator

MLD = Million Liters per Day

# Methodology

Generate synthetic daily water supply and consumption data

Calculate daily water loss

Apply Z-score to detect abnormal values

Mark days with |Z-score| > 2 as leakage suspects

Visualize results using line plots and highlighted points

# Output

Line plot showing daily water loss trend

Highlighted points indicating possible leakage

Printed table of complete data and leakage days

#Z-Score Formula Used
𝑍
=
(
𝑋
−
𝜇
)
𝜎
Z=
σ
(X−μ)
	​


Where:

X = observed value

μ = mean

σ = standard deviation

If |Z| > 2, the value is considered abnormal.

# How to Run the Project
Install Required Libraries
pip install pandas numpy matplotlib scipy

Run the Python Script
python water_pipeline_leakage_analysis.py

# Sample Output

Water Loss Trend Graph

Red markers showing leakage detection

(Add screenshots in a screenshots/ folder for better presentation)

# Difficulty Level

Medium
Suitable for:

Minor-1 Project

Statistics / Data Science students

Python beginners

# Future Enhancements

Use real sensor-based water data

Apply machine learning models

Zone-wise leakage detection

IoT-based monitoring system

