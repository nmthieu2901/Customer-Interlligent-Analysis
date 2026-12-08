"""Internal clustering metrics in the fitted RFM feature space, without ground truth."""
import numpy as np
import pandas as pd
from sklearn.metrics import silhouette_samples, davies_bouldin_score
from scipy.optimize import linear_sum_assignment


def align_labels_to_reference(reference, trial, k):
    """Match cluster IDs by maximum overlap, for presentation only (not ARI)."""
    reference = np.asarray(reference, dtype=int)
    trial = np.asarray(trial, dtype=int)
    if reference.shape != trial.shape or reference.ndim != 1:
        raise ValueError('Reference and trial labels must align customer by customer')
    if set(np.unique(reference)) != set(range(k)) or set(np.unique(trial)) != set(range(k)):
        raise ValueError('All K clusters must be present')
    overlap = np.zeros((k, k), dtype='int64')
    np.add.at(overlap, (reference, trial), 1)
    reference_ids, trial_ids = linear_sum_assignment(-overlap)
    mapping = dict(zip(trial_ids.tolist(), reference_ids.tolist()))
    aligned = np.array([mapping[label] for label in trial], dtype='int64')
    for old_id, new_id in mapping.items():
        assert (aligned == new_id).sum() == (trial == old_id).sum()
    assert set(np.unique(aligned)) == set(range(k))
    return aligned, mapping


def profile_rfm_clusters(rfm, labels, flags):
    """Profile raw RFM, with explicit population and separate overlapping flags."""
    if not isinstance(labels, pd.Series) or not labels.index.equals(rfm.index):
        raise ValueError('Label Series must have the same ordered CustomerID index as RFM')
    if not flags.index.equals(rfm.index) or labels.isna().any():
        raise ValueError('Review flags and labels must align with RFM')
    frame = rfm[['recency_days', 'frequency_orders', 'monetary_gbp']].copy()
    frame['cluster_id'] = labels
    for col in ['has_any_cancellation', 'monetary_above_p99', 'known_product_cancellation_candidate']:
        frame[col] = flags[col].astype(bool)
    profile = frame.groupby('cluster_id').agg(
        customers=('recency_days', 'size'),
        median_recency_days=('recency_days', 'median'),
        q25_recency_days=('recency_days', lambda s: s.quantile(.25)),
        q75_recency_days=('recency_days', lambda s: s.quantile(.75)),
        median_frequency_orders=('frequency_orders', 'median'),
        mean_frequency_orders=('frequency_orders', 'mean'),
        q25_frequency_orders=('frequency_orders', lambda s: s.quantile(.25)),
        q75_frequency_orders=('frequency_orders', lambda s: s.quantile(.75)),
        total_orders=('frequency_orders', 'sum'),
        median_monetary_gbp=('monetary_gbp', 'median'),
        mean_monetary_gbp=('monetary_gbp', 'mean'),
        q25_monetary_gbp=('monetary_gbp', lambda s: s.quantile(.25)),
        q75_monetary_gbp=('monetary_gbp', lambda s: s.quantile(.75)),
        purchase_value_gbp=('monetary_gbp', 'sum'),
        customers_with_any_cancellation=('has_any_cancellation', 'sum'),
        customers_monetary_above_p99=('monetary_above_p99', 'sum'),
        known_product_cancellation_customers=('known_product_cancellation_candidate', 'sum'),
    )
    profile['pct_customers'] = profile.customers / len(rfm) * 100
    profile['pct_known_customer_value'] = profile.purchase_value_gbp / rfm.monetary_gbp.sum() * 100
    profile['pct_with_any_cancellation_in_cluster'] = profile.customers_with_any_cancellation / profile.customers * 100
    profile['pct_monetary_above_p99_in_cluster'] = profile.customers_monetary_above_p99 / profile.customers * 100
    assert profile.customers.sum() == len(rfm)
    assert profile.total_orders.sum() == rfm.frequency_orders.sum()
    assert np.isclose(profile.purchase_value_gbp.sum(), rfm.monetary_gbp.sum())
    return profile.reset_index()


def evaluate_kmeans(features, model, *, small_cluster_pct=5.0):
    values = np.asarray(features, dtype=float)
    labels = model.labels_
    k = model.n_clusters
    if len(values) != len(labels) or not np.isfinite(values).all():
        raise ValueError('Labels must align with finite input features')
    counts = np.bincount(labels, minlength=k)
    assert counts.sum() == len(values) and (counts > 0).all()
    # Full population, original fitted 3D space, Euclidean distance; no PCA/subsampling.
    silhouette = silhouette_samples(values, labels, metric='euclidean')
    reconstructed_inertia = np.square(values - model.cluster_centers_[labels]).sum()
    assert np.isclose(reconstructed_inertia, model.inertia_, rtol=1e-8, atol=1e-8)
    metrics = {
        'k': k, 'inertia_wcss': model.inertia_,
        'silhouette_mean': float(silhouette.mean()),
        'davies_bouldin': float(davies_bouldin_score(values, labels)),
        'min_cluster_customers': int(counts.min()), 'max_cluster_customers': int(counts.max()),
        'min_cluster_pct': float(counts.min() / len(values) * 100),
        'max_cluster_pct': float(counts.max() / len(values) * 100),
        'size_ratio_max_min': float(counts.max() / counts.min()),
        'clusters_below_review_pct': int((counts / len(values) * 100 < small_cluster_pct).sum()),
        'negative_silhouette_customers': int((silhouette < 0).sum()),
        'negative_silhouette_pct': float((silhouette < 0).mean() * 100),
        'n_iter_best_run': int(model.n_iter_),
        'best_run_reached_max_iter': bool(model.n_iter_ >= model.max_iter),
        'evaluation_customers': len(values),
    }
    detail = pd.DataFrame({'cluster_id': labels, 'silhouette': silhouette})
    cluster_stats = detail.groupby('cluster_id').agg(
        customers=('silhouette', 'size'), mean_silhouette=('silhouette', 'mean'),
        min_silhouette=('silhouette', 'min'), max_silhouette=('silhouette', 'max'),
        negative_silhouette_customers=('silhouette', lambda s: s.lt(0).sum()))
    cluster_stats['pct_customers'] = cluster_stats.customers / len(values) * 100
    cluster_stats['k'] = k
    assert np.isclose(np.average(cluster_stats.mean_silhouette, weights=cluster_stats.customers), silhouette.mean())
    return metrics, cluster_stats.reset_index(), silhouette
