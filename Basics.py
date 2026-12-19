import csv
file_name = "tasks.csv"
with open("tasks.csv","w",newline="") as f:
    writer = csv.writer(f)
    writer.writerow(["Name","Tasks"])
    writer.writerows([["Payal","CSV File"],["Rashmi","Python"],["Raaj","Academics"]])
with open("tasks.csv","r") as k:
    reader = csv.DictReader(k)
    for row in reader:
        print(row["Name"], "-",row["Tasks"])
with open("tasks.csv","a",newline='') as g:
    csv.writer(g).writerows([
        ["Vikram","Brahmastra"],
         ["Anjali","ISc"]
    ])
with open('tasks.csv',"r") as k:
    reader = csv.DictReader(k)
    for row in reader:
        print(row["Name"],"-",row["Tasks"])

