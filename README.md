# 🐿️ Squirrel Census Data Analysis  
Data analysis of the Central Park Squirrel Census using Python and **pandas**.

## 📌 Objective  
The project analyzes a CSV file containing records from the *Central Park Squirrel Census* and produces a summary of the number of squirrels by fur color. It serves as a practical introduction to **data analysis** and the use of pandas DataFrames to transform real‑world data into structured information.

---

## 📁 Data Used  
The file **2018_Central_Park_Squirrel_Census_-_Squirrel_Data.csv** contains several columns describing squirrel observations, including:

- Location  
- Behaviors  
- Fur color  
- Observation conditions  

The project specifically uses the **Primary Fur Color** column to identify and count the existing colors.

---

## 🔍 Features  

### **1. Dataset loading**  
The program loads the CSV file and converts it into a structured table for analysis.

### **2. Fur color identification**  
Extracts all recorded fur colors, removing null and duplicate values.

### **3. Squirrel count by color**  
Counts how many squirrels exist for each identified color, producing a simple statistical summary.

### **4. Exporting results**  
Generates a new CSV file (**squirrel_count.csv**) containing:

- Fur color  
- Number of squirrels observed  

---

## 🧠 Learning Outcomes  
This project reinforces essential concepts:

- CSV file manipulation  
- Tabular data structures with pandas  
- Data cleaning and filtering  
- Extraction of unique values  
- Counting and aggregating information  
- Exporting results to new files  
