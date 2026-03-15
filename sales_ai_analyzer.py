import pandas as pd
import matplotlib.pyplot as plt
import tkinter as tk
from tkinter import messagebox, simpledialog
from sklearn.linear_model import LinearRegression

# Load Excel File
data = pd.read_excel(r"D:\PYTHON\sales_data.xlsx")
print(data.columns)

# ---------------- BASIC ANALYSIS ---------------- #

def total_sales():
    total = data["SALES"].sum()
    messagebox.showinfo("Total Sales", f"Total Sales: {total}")

def average_sales():
    avg = data["SALES"].mean()
    messagebox.showinfo("Average Sales", f"Average Sales: {round(avg,2)}")

# ---------------- GRAPH ANALYSIS ---------------- #

def region_sales():
    region = data.groupby("REGION")["SALES"].sum()
    region.plot(kind="bar")
    plt.title("Region Wise Sales")
    plt.xlabel("Region")
    plt.ylabel("Sales")
    plt.show()

def month_sales():
    month = data.groupby("MONTH")["SALES"].sum()
    month.plot(kind="bar")
    plt.title("Month Wise Sales")
    plt.xlabel("Month")
    plt.ylabel("Sales")
    plt.show()

def performance_chart():
    perf = data["PERFORMANCE"].value_counts()
    perf.plot(kind="pie", autopct="%1.1f%%")
    plt.title("Performance Distribution")
    plt.show()

# ---------------- TOP PERFORMERS ---------------- #

def top_performers():
    top = data.sort_values(by="SALES", ascending=False).head(10)
    messagebox.showinfo("Top 10 Performers", str(top[["NAME","SALES"]]))

# ---------------- SEARCH EMPLOYEE ---------------- #

def search_employee():
    name = entry.get()
    result = data[data["NAME"].str.contains(name, case=False)]

    if result.empty:
        messagebox.showinfo("Result", "Employee Not Found")
    else:
        messagebox.showinfo("Employee Data", str(result))

# ---------------- REPORT GENERATOR ---------------- #

def generate_report():
    region = data.groupby("REGION")["SALES"].sum()
    month = data.groupby("MONTH")["SALES"].sum()
    top = data.sort_values(by="SALES", ascending=False).head(10)
    performance = data["PERFORMANCE"].value_counts()

    with pd.ExcelWriter("sales_report.xlsx", engine="xlsxwriter") as writer:

        data.to_excel(writer, sheet_name="Full Data", index=False)
        region.to_excel(writer, sheet_name="Region Sales")
        month.to_excel(writer, sheet_name="Month Sales")
        top.to_excel(writer, sheet_name="Top Performers")
        performance.to_excel(writer, sheet_name="Performance")

    messagebox.showinfo("Success", "Report Generated: sales_report.xlsx")

# ---------------- AI SALES PREDICTION ---------------- #

def ai_prediction():

    X = data[["TARGET","BONUS"]]
    y = data["SALES"]

    model = LinearRegression()
    model.fit(X,y)

    target = simpledialog.askfloat("Input","Enter Target")
    bonus = simpledialog.askfloat("Input","Enter Bonus")

    prediction = model.predict([[target,bonus]])

    messagebox.showinfo("AI Prediction", f"Predicted Sales: {int(prediction[0])}")

# ---------------- GUI ---------------- #

window = tk.Tk()
window.title("AI Sales Data Analyzer")
window.geometry("450x600")

title = tk.Label(window,text="AI SALES DATA ANALYZER",font=("Arial",16,"bold"))
title.pack(pady=10)

tk.Button(window,text="Total Sales",width=30,command=total_sales).pack(pady=5)
tk.Button(window,text="Average Sales",width=30,command=average_sales).pack(pady=5)

tk.Button(window,text="Region Wise Sales Graph",width=30,command=region_sales).pack(pady=5)
tk.Button(window,text="Month Wise Sales Graph",width=30,command=month_sales).pack(pady=5)
tk.Button(window,text="Performance Chart",width=30,command=performance_chart).pack(pady=5)

tk.Button(window,text="Top 10 Performers",width=30,command=top_performers).pack(pady=5)

tk.Label(window,text="Search Employee").pack()

entry = tk.Entry(window,width=30)
entry.pack()

tk.Button(window,text="Search",command=search_employee).pack(pady=5)

tk.Button(window,text="Generate Excel Report",width=30,command=generate_report).pack(pady=10)

tk.Button(window,text="AI Sales Prediction",width=30,command=ai_prediction).pack(pady=10)

window.mainloop()
