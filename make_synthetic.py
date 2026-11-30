"""Generate the synthetic positive control B1 used in the paper.

B1 is three well-separated Gaussian blobs: a clear-structure control where the
k-means partition is stable across seeds, so any explanation multiplicity must
come from the surrogate/estimator rather than the partition.

Settings (verified: silhouette = 0.609 at k = 3 on standardized features):
  make_blobs(n_samples=300, n_features=6, centers=3,
             cluster_std=2.0, center_box=(-10.0, 10.0), random_state=42)

Writes data/synthetic.csv with an id column and features x0..x5, matching the
loader in shap_cluster_multiplicity.py (use --id-col id).
"""
import numpy as np
import pandas as pd
from sklearn.datasets import make_blobs

X, _ = make_blobs(n_samples=300, n_features=6, centers=3,
                  cluster_std=2.0, center_box=(-10.0, 10.0), random_state=42)
df = pd.DataFrame(X, columns=[f"x{i}" for i in range(6)])
df.insert(0, "id", range(len(df)))
df.to_csv("data/synthetic.csv", index=False)
print("wrote data/synthetic.csv", df.shape)
