import csv
with open("D:\\diabetes.csv",newline="") as f:
    reader = csv.reader(f)
    for row in reader:
        print (row)