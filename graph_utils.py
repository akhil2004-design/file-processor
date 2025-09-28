import pandas as pd
import matplotlib.pyplot as plt

def plot_graph_from_csv(csv_path):
    df = pd.read_csv(csv_path)
    plt.figure(figsize=(8,5))
    df.plot(kind='line')
    plt.title("CSV Data Plot")
    plt.xlabel("Index")
    plt.ylabel("Values")
    plt.tight_layout()
    return plt
