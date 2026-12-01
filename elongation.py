import numpy as np
import matplotlib.pyplot as plt
import csv
rate_of_elongation=[]
tubulin_concentration=[]
with open(file='elongation.csv',mode='r') as F:
    reader=csv.reader(F)
    for row in reader:
        rate_of_elongation.append(float(row[0]))
        tubulin_concentration.append(float(row[1]))
        

plt.scatter(tubulin_concentration,rate_of_elongation)
plt.grid()
plt.show()
