"""
Program Name: Lab16_cgebrezgi-1.py
Author: Caleb Gebrezgi
Purpose: Reads and plots OHUR.csv using matplotlib.
Date: 12/04/2026
"""

import csv
import datetime
import matplotlib.pyplot as plt


dates = []
rates = []

with open("OHUR.csv") as f:
    reader = csv.reader(f)
    for i, row in enumerate(reader):
        if i == 0:
            header = row  
            continue
        try:
            date = datetime.datetime.strptime(row[0], "%Y-%m-%d")
            rate = float(row[1])
        except ValueError:
            continue 
        dates.append(date)
        rates.append(rate)

        plt.plot(dates, rates, color="blue")
plt.title("Ohio Unemployment (by Month): 1976 - 2022")
plt.xlabel("Date")
plt.ylabel("Unemp Rate")
plt.savefig("ohio_unemployment.png")

