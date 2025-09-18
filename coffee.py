import numpy as np
import csv
import plotly.express as px


def plot_fig(datapath):
  with open(datapath) as csvfile:
    df = csv.DictReader(csvfile)
    fig = px.scatter(df, x = "Coffee in ml", y = "sleep in hours")

    fig.show()

def get_data_source(datapath):
  Coffee_in_ml = []
  sleep_in_hours = []
  with open(datapath) as csvfile:
    csvreader = csv.DictReader(csvfile)
    for row in csvreader:
      Coffee_in_ml.append(float(row["Coffee in ml"]))
      sleep_in_hours.append(float(row["sleep in hours"]))

  return{"x": Coffee_in_ml, "y": sleep_in_hours}

def find_corellation(Datasource):
  corellation = np.corrcoef(Datasource["x"], Datasource["y"])
  print("corellation is equal to", corellation[0,1])

datapath="cups of coffee vs hours of sleep.csv"
Datasource=get_data_source(datapath)

find_corellation(Datasource)
plot_fig(datapath)