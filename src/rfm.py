"""Customer-level RFM and three-level, tie-preserving scoring baseline."""
import numpy as np
import pandas as pd
from sklearn.compose import ColumnTransformer
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import FunctionTransformer, StandardScaler, RobustScaler

FEATURES = ['recency_days', 'frequency_orders', 'monetary_gbp']


def make_feature_pipeline(*, log_recency=False, robust=False):
    """Persistable RFM-only preprocessing; log F/M, optionally R, then scale.

    No customer identifier, baseline score or rule label is a feature.
    """
    transforms = [
        ('recency', FunctionTransformer(np.log1p, feature_names_out='one-to-one')
         if log_recency else 'passthrough', ['recency_days']),
        ('frequency_monetary', FunctionTransformer(np.log1p, feature_names_out='one-to-one'),
         ['frequency_orders', 'monetary_gbp']),
    ]
    return Pipeline([
        ('transform', ColumnTransformer(transforms, verbose_feature_names_out=False)),
        ('scale', RobustScaler() if robust else StandardScaler()),
    ])


def build_rfm(lines, snapshot_date='2011-12-10'):
    snapshot = pd.Timestamp(snapshot_date).normalize()
    required = {'CustomerID', 'InvoiceNo', 'invoice_date', 'line_amount'}
    if not required.issubset(lines.columns):
        raise ValueError('Missing RFM input columns')
    if lines.empty or pd.isna(snapshot):
        raise ValueError('RFM requires nonempty input and a valid snapshot')
    if lines.CustomerID.isna().any() or lines.InvoiceNo.isna().any():
        raise ValueError('RFM requires identified customers and valid invoices')
    if (lines.invoice_date.isna().any() or not lines.line_amount.gt(0).all()
            or not np.isfinite(lines.line_amount).all()):
        raise ValueError('Missing dates or nonpositive purchase values')
    if lines.groupby('InvoiceNo').invoice_date.nunique().gt(1).any():
        raise ValueError('Invoice representative date is inconsistent across lines')
    if snapshot <= lines.invoice_date.max().normalize():
        raise ValueError('Snapshot must follow the last observed purchase date')
    if lines.groupby('InvoiceNo').CustomerID.nunique().gt(1).any():
        raise ValueError('Invoice assigned to multiple customers')
    result = lines.groupby('CustomerID').agg(
        first_purchase_date=('invoice_date', 'min'),
        last_purchase_date=('invoice_date', 'max'),
        frequency_orders=('InvoiceNo', 'nunique'), monetary_gbp=('line_amount', 'sum'))
    result['recency_days'] = (snapshot - result.last_purchase_date.dt.normalize()).dt.days
    result['observed_history_days'] = (snapshot - result.first_purchase_date.dt.normalize()).dt.days
    result['snapshot_date'] = snapshot
    result = result[FEATURES + ['first_purchase_date', 'last_purchase_date', 'observed_history_days', 'snapshot_date']]
    assert result.index.is_unique and not result[FEATURES].isna().any().any()
    assert result.recency_days.ge(1).all() and result.frequency_orders.ge(1).all()
    assert np.isclose(result.monetary_gbp.sum(), lines.line_amount.sum())
    assert result.frequency_orders.sum() == lines.InvoiceNo.nunique()
    return result


def score_rfm(rfm, levels=3):
    """Empirical percentile midranks: ties share a score; buckets need not be equal.

    Larger score always means more recent / more invoices / more purchase value.
    Relative in-sample ranks must be recomputed for a new snapshot.
    """
    if levels != 3:
        raise ValueError('The approved baseline uses exactly 3 score levels')
    scored = rfm.copy()
    for col, name, ascending in [('recency_days', 'R_score', False),
                                  ('frequency_orders', 'F_score', True),
                                  ('monetary_gbp', 'M_score', True)]:
        score = np.ceil(rfm[col].rank(method='average', pct=True, ascending=ascending) * levels)
        scored[name] = score.clip(1, levels).astype('int64')
        assert scored.groupby(col)[name].nunique().le(1).all()
    scored['rfm_code'] = scored[['R_score', 'F_score', 'M_score']].astype(str).agg(''.join, axis=1)
    scored['score_sum'] = scored[['R_score', 'F_score', 'M_score']].sum(axis=1)
    # Approved descriptive rules, evaluated in this priority order.
    high, low = 3, 1
    scored['baseline_group'] = np.select([
        scored.R_score.ge(high) & scored.frequency_orders.eq(1),
        scored.R_score.ge(high) & scored.F_score.ge(high),
        scored.R_score.le(low) & scored.M_score.ge(high),
        scored.R_score.le(low),
    ], ['Recent, one invoice', 'Recent, high frequency',
        'Less recent, high purchase value', 'Less recent, other'],
       default='Intermediate profile')
    return scored


def score_boundaries(scored, levels):
    rows = []
    for feature, score in zip(FEATURES, ['R_score', 'F_score', 'M_score']):
        for level in range(1, levels + 1):
            values = scored.loc[scored[score].eq(level), feature]
            rows.append({'score_levels': levels, 'feature': feature, 'score': level,
                         'customers': len(values), 'pct_customers': len(values) / len(scored) * 100,
                         'observed_min': values.min(), 'observed_max': values.max()})
    return pd.DataFrame(rows)


def profile_groups(scored):
    profile = scored.groupby('baseline_group').agg(
        customers=('monetary_gbp', 'size'), median_recency_days=('recency_days', 'median'),
        median_frequency_orders=('frequency_orders', 'median'), median_monetary_gbp=('monetary_gbp', 'median'),
        purchase_value_gbp=('monetary_gbp', 'sum'))
    profile['pct_customers'] = profile.customers / len(scored) * 100
    profile['pct_known_customer_value'] = profile.purchase_value_gbp / scored.monetary_gbp.sum() * 100
    assert profile.customers.sum() == len(scored)
    assert np.isclose(profile.purchase_value_gbp.sum(), scored.monetary_gbp.sum())
    return profile
