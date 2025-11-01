# Project Samarth — Intelligent Q&A System for Agriculture & Climate

This project is my submission for **Project Samarth**, part of the Bharat Digital Fellowship Challenge.  
It demonstrates how government data from **data.gov.in** can be used to generate cross-domain insights between **agriculture** and **climate** through an intelligent question-answering system.

---

## 🚀 Overview
The system allows users to compare:
- **Average rainfall** between two Indian states (based on IMD data)
- **Top 3 crops** produced in each state (based on Ministry of Agriculture data)

It integrates data from:
- India Meteorological Department (IMD) — *Rainfall dataset*
- Ministry of Agriculture & Farmers Welfare — *Crop Production dataset*

---

## 🧠 How It Works
1. Loads and cleans data from both sources.
2. Takes user input (two state names).
3. Calculates:
   - Mean annual rainfall (from IMD)
   - Top crops by total production (from Agriculture dataset)
4. Displays results with proper source citations.

---

## 🧰 Tech Stack
- **Python (Flask)** for backend
- **Pandas** for data analysis
- **HTML + Jinja2** for front-end template
- **data.gov.in** datasets for open government data

---

## 📊 Example Usage
Input:
State 1: Maharashtra
State 2: Punjab

Output:
Average Rainfall:
Maharashtra — 950 mm
Punjab — 710 mm

Top Crops:
Maharashtra — Cotton, Sugarcane, Rice
Punjab — Wheat, Rice, Maize
