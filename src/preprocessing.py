"""Deterministic cleaning for Online Retail; raw inputs are never modified."""
from __future__ import annotations

import numpy as np
import pandas as pd

RAW_COLUMNS = ['InvoiceNo', 'StockCode', 'Description', 'Quantity',
               'InvoiceDate', 'UnitPrice', 'CustomerID', 'Country']
# Explicit mappings established by inspecting descriptions, not by a broad regex.
ADJUSTMENT_CODES = {'M', 'B', 'BANK CHARGES', 'AMAZONFEE', 'CRUK', 'D', 'S'}
SHIPPING_CODES = {'POST', 'DOT', 'C2'}


def summarize_sales(frame):
    """Purchase metrics for a specified positive-sales population."""
    known = frame.loc[frame.CustomerID.notna()]
    return {
        'rows': len(frame), 'invoices': frame.InvoiceNo.nunique(),
        'known_customers': frame.CustomerID.nunique(),
        'purchase_value_gbp': frame.line_amount.sum(),
        'known_customer_value_gbp': known.line_amount.sum(),
    }


def clean_retail(raw: pd.DataFrame):
    """Return cleaned tables, exclusive removal ledger and diagnostic audits.

    Exact duplicates use the original eight values, before normalization.
    source_row_id is the corresponding Excel row number (header is row 1).
    First matching removal reason owns each excluded row; flags can overlap.
    """
    if set(raw.columns) != set(RAW_COLUMNS):
        raise ValueError('Unexpected raw schema')
    x = raw[RAW_COLUMNS].copy().reset_index(drop=True)
    original_duplicate = x.duplicated(subset=RAW_COLUMNS, keep='first')
    x.insert(0, 'source_row_id', np.arange(len(x)) + 2)
    for c in ['InvoiceNo', 'StockCode', 'Description', 'Country']:
        x[c] = x[c].astype('string').str.strip().replace('', pd.NA)
    x['InvoiceNo'] = x.InvoiceNo.str.upper()
    for c in ['Quantity', 'UnitPrice']:
        x[c] = pd.to_numeric(x[c], errors='coerce')
    x['InvoiceDate'] = pd.to_datetime(x.InvoiceDate, errors='coerce')
    customer = pd.to_numeric(x.CustomerID, errors='coerce')
    bad_id = x.CustomerID.notna() & (
        customer.isna() | ~np.isfinite(customer) | customer.le(0) | customer.mod(1).ne(0))
    # Do not silently turn malformed known IDs into anonymous customers.
    if bad_id.any():
        raise ValueError(f'{bad_id.sum()} malformed CustomerID values require review')
    x['CustomerID'] = customer.astype('Int64').astype('string')
    key = x.StockCode.str.upper()
    x['line_type'] = 'merchandise'
    x.loc[key.isin(SHIPPING_CODES), 'line_type'] = 'shipping'
    x.loc[key.str.startswith('GIFT_', na=False), 'line_type'] = 'gift_voucher'
    x.loc[key.isin(ADJUSTMENT_CODES), 'line_type'] = 'adjustment_or_sample'
    x['line_amount'] = x.Quantity * x.UnitPrice

    cancellation = x.InvoiceNo.str.startswith('C', na=False)
    invalid_core = (x.InvoiceNo.isna() | x.StockCode.isna() | x.Country.isna()
                    | x.InvoiceDate.isna() | x.Quantity.isna() | x.UnitPrice.isna()
                    | ~np.isfinite(x.Quantity) | ~np.isfinite(x.UnitPrice)
                    | ~np.isfinite(x.line_amount))
    flags = pd.DataFrame({
        'cancellation': cancellation,
        'invalid_core_fields': invalid_core,
        'quantity_nonpositive': x.Quantity.le(0),
        'unitprice_nonpositive': x.UnitPrice.le(0),
        'adjustment_or_sample': x.line_type.eq('adjustment_or_sample'),
        'exact_duplicate_extra': original_duplicate,
        'customer_missing': x.CustomerID.isna(),
        'description_missing': x.Description.isna(),
    }).fillna(False).astype(bool)
    # Candidate universe for controlled sensitivity comparisons (not final KPIs).
    positive_candidates = x.loc[~cancellation & ~invalid_core & x.Quantity.gt(0) & x.UnitPrice.gt(0)]
    before_dedup = positive_candidates.loc[positive_candidates.line_type.ne('adjustment_or_sample')]
    sales = before_dedup.loc[~original_duplicate.loc[before_dedup.index]].copy()
    adjustment_excluded = positive_candidates.loc[positive_candidates.line_type.eq('adjustment_or_sample')]
    reasons = pd.Series(pd.NA, index=x.index, dtype='string')
    audit = []
    for rule in ['cancellation', 'invalid_core_fields', 'quantity_nonpositive',
                 'unitprice_nonpositive', 'adjustment_or_sample', 'exact_duplicate_extra']:
        before = reasons.isna()
        remove = before & flags[rule]
        reasons.loc[remove] = rule
        audit.append({
            'rule': rule, 'count_before': int(before.sum()),
            'removed_rows': int(remove.sum()), 'count_after': int(reasons.isna().sum()),
            'removed_invoice_ids': int(x.loc[remove, 'InvoiceNo'].nunique()),
            'removed_known_customer_ids': int(x.loc[remove, 'CustomerID'].nunique()),
            # Signed raw line value, not gross or net revenue.
            'removed_raw_line_value_gbp': x.loc[remove, 'line_amount'].sum(),
        })
    excluded = x.loc[reasons.notna()].copy()
    excluded['removal_reason'] = reasons.loc[excluded.index]
    assert set(sales.source_row_id) == set(x.loc[reasons.isna(), 'source_row_id'])
    sales['sale_valid'] = True
    customers = sales.loc[sales.CustomerID.notna()].copy()
    anonymous = sales.loc[sales.CustomerID.isna()].copy()

    # Guard against ambiguous invoices before aggregating with first().
    groups = sales.groupby('InvoiceNo', sort=True)
    if groups.CustomerID.nunique(dropna=False).gt(1).any() or groups.Country.nunique(dropna=False).gt(1).any():
        raise ValueError('Conflicting customer/country within invoice')
    orders = groups.agg(
        invoice_date=('InvoiceDate', 'min'), last_line_date=('InvoiceDate', 'max'),
        customer_id=('CustomerID', 'first'), country=('Country', 'first'),
        invoice_total=('line_amount', 'sum'), n_items=('Quantity', 'sum'),
        n_lines=('source_row_id', 'size'), n_unique_stockcodes=('StockCode', 'nunique'),
        timestamp_count=('InvoiceDate', 'nunique'))
    orders['timestamp_span_seconds'] = (orders.last_line_date - orders.invoice_date).dt.total_seconds()
    # Larger or cross-day spreads must be reviewed rather than silently accepted.
    if orders.timestamp_span_seconds.gt(60).any() or orders.invoice_date.dt.normalize().ne(orders.last_line_date.dt.normalize()).any():
        raise ValueError('Invoice timestamp spread exceeds reviewed one-minute tolerance')
    invoice_dates = sales.InvoiceNo.map(orders.invoice_date)
    sales['invoice_date'] = invoice_dates
    customers['invoice_date'] = customers.InvoiceNo.map(orders.invoice_date)
    anonymous['invoice_date'] = anonymous.InvoiceNo.map(orders.invoice_date)

    sensitivity = pd.DataFrame({
        'positive_candidates_including_adjustments_and_duplicates': summarize_sales(positive_candidates),
        'after_adjustment_exclusion_before_dedup': summarize_sales(before_dedup),
        'final_sales_after_dedup': summarize_sales(sales),
    }).T
    removed_duplicates = before_dedup.loc[original_duplicate.loc[before_dedup.index]]
    duplicate_impact = pd.Series({
        'removed_rows': len(removed_duplicates),
        'purchase_value_removed_gbp': removed_duplicates.line_amount.sum(),
        'pct_value_removed': 100 * removed_duplicates.line_amount.sum() / before_dedup.line_amount.sum(),
        'invoice_count_change': before_dedup.InvoiceNo.nunique() - sales.InvoiceNo.nunique(),
        'known_customer_count_change': before_dedup.CustomerID.nunique() - sales.CustomerID.nunique(),
    }, name='value').to_frame()

    # Meaningful invariants: row partition, invoice totals and population scopes.
    assert len(raw) == len(sales) + len(excluded)
    assert not set(sales.source_row_id).intersection(excluded.source_row_id)
    assert set(sales.source_row_id).union(excluded.source_row_id) == set(x.source_row_id)
    assert len(customers) + len(anonymous) == len(sales)
    assert sales.Quantity.gt(0).all() and sales.UnitPrice.gt(0).all()
    assert np.isfinite(sales.line_amount).all() and sales.line_amount.gt(0).all()
    assert not sales.InvoiceNo.str.startswith('C').any()
    assert not sales.line_type.eq('adjustment_or_sample').any()
    assert customers.CustomerID.notna().all()
    assert np.isclose(sales.line_amount.sum(), orders.invoice_total.sum())
    assert np.isclose(sales.line_amount.sum(), customers.line_amount.sum() + anonymous.line_amount.sum())
    assert np.isclose(before_dedup.line_amount.sum(), sales.line_amount.sum() + removed_duplicates.line_amount.sum())
    assert not original_duplicate.loc[sales.index].any()
    assert sum(a['removed_rows'] for a in audit) == len(excluded)
    return {
        'sales_lines_clean': sales, 'customer_sales_lines': customers,
        'anonymous_sales_lines': anonymous, 'orders': orders.reset_index(),
        'cancellations': excluded.loc[excluded.removal_reason.eq('cancellation')].copy(),
        'excluded_lines': excluded, 'quality_report': pd.DataFrame(audit),
        'raw_quality_flags': flags,
        'sensitivity': sensitivity, 'duplicate_impact': duplicate_impact,
        'adjustments_positive_excluded': adjustment_excluded,
    }
