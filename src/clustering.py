"""Reproducible K-Means fitting on the approved three-feature RFM space."""
import numpy as np
from sklearn.cluster import KMeans


def fit_kmeans(features, k, *, random_state=42, n_init=20, max_iter=300, tol=1e-4):
    values = np.asarray(features, dtype=float)
    if values.ndim != 2 or values.shape[1] != 3:
        raise ValueError('K-Means input must contain exactly three transformed RFM features')
    if not np.isfinite(values).all():
        raise ValueError('Feature values must be finite')
    if not 2 <= k < len(values):
        raise ValueError('Require 2 <= K < number of customers')
    model = KMeans(n_clusters=k, init='k-means++', n_init=n_init,
                   random_state=random_state, max_iter=max_iter, tol=tol, algorithm='lloyd')
    model.fit(features)
    if len(np.unique(model.labels_)) != k:
        raise ValueError('Fewer observed clusters than requested K; inspect duplicate features')
    assert np.array_equal(model.predict(features), model.labels_)
    return model
