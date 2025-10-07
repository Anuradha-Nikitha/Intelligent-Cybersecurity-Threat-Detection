import pandas as pd, numpy as np
def generate_csv(path="synthetic_network.csv", rows=500):
    t = pd.date_range(end=pd.Timestamp.now(), periods=rows, freq='S')
    vals = np.clip((np.cumsum(np.random.randn(rows))*0.5 + 50), 0, 100)
    df = pd.DataFrame({"timestamp": t, "traffic_score": vals})
    df.to_csv(path, index=False)
    print("Saved", path)

if __name__ == "__main__":
    generate_csv()
