import os
import json
import openpyxl
print(os.listdir(os.curdir + "/Data"))

directories = os.listdir(os.curdir + "/Data")

alldata= []
for d in directories:
    Book = openpyxl.load_workbook(f"Data/{d}")
    Sheet = Book.active
    row = Sheet.max_row
    print(d)
    for i in range(row):
        j= i+1
        print(Sheet.cell(j+1,2).value)
        # print(d.split(".")[0])
        data = {
                "id": str(Sheet.cell(j+1,4).value).replace("https://divar.ir/real-estate/agencies/",""),
                "agency": Sheet.cell(j+1,1).value,
                "created_at": f"{d.split(".")[0]}",
                "agents": Sheet.cell(j+1,2).value,
                "posts": Sheet.cell(j+1,3).value,
                "rank": Sheet.cell(j+1,6).value
            }
        alldata.append(data)

json_string = json.dumps(alldata)
print(type(json_string))
print(json_string)
