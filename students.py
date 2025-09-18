import numpy as np
import pandas as pd
import csv
import plotly.express as px

def plot_fig(datapath):
    # Use pandas to load and sort the data
    df = pd.read_csv(datapath)
    df = df.sort_values(by="Marks In Percentage")

    fig = px.scatter(df, x="Marks In Percentage", y="Days Present", title="Student Marks vs Days Present")
    fig.show()

def get_data_source(datapath):
    Marks_In_Percentage = []
    Days_Present = []
    with open(datapath) as csvfile:
        csvreader = csv.DictReader(csvfile)
        for row in csvreader:
            Marks_In_Percentage.append(float(row["Marks In Percentage"]))
            Days_Present.append(float(row["Days Present"]))

    return {"x": Marks_In_Percentage, "y": Days_Present}

def find_corellation(Datasource):
    corellation = np.corrcoef(Datasource["x"], Datasource["y"])
    print("Correlation is equal to", corellation[0, 1])

datapath = "Student Marks vs Days Present.csv"
Datasource = get_data_source(datapath)

find_corellation(Datasource)
plot_fig(datapath)
