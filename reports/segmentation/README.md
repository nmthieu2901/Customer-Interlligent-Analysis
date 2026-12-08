# K-Means evaluation — Parts 1–12

Notebook 05 evaluates K=2–8 on all 4,334 customers, then investigates user-selected candidates K=2,3,8 with 5 seeds (7,21,42,84,123), n_init=20 per seed, unchanged preprocessing, full-population 3D Euclidean silhouette and reference seed 42.

Read k_comparison.csv for the initial experiment; stability_runs.csv and stability_summary.csv for metric variation; stability_pairwise_ari.csv for all 10 seed pairs per K. ARI uses original labels. Hungarian maximum-overlap matching only aligns IDs for profile/label diagnostics; mappings are explicit. Consistency includes the reference run and is not prediction confidence. No resampling or temporal stability was tested.

candidate_profiles.csv gives raw-unit profiles at seed 42, candidate_profiles_by_seed.csv and candidate_profile_stability.csv show aligned variation. Customer shares use all 4,334 customers; monetary shares use total gross valid purchases with known ID, not net revenue. Cancellation and P99 flags overlap; flag percentages use the cluster population. small_cluster_review.csv lists groups under 5%, a review marker rather than rejection. candidate_findings.md contains result-derived observations.

Models and per-customer labels remain local under models/segmentation/ and data/processed/. Source RFM preprocessing is unchanged. Figures seg_01...07 annotate measurements. The user approved K=3; customer labels are exported and Approved business names and action proposals are recorded in Part 12. Sensitivity, PCA and baseline comparison are now complete; K=3 is approved; business names and proposed actions are approved in Part 12.


## Parts 8–10

sensitivity_scenarios.csv defines populations and excluded gross purchase value. sensitivity_results.csv measures 8 scenarios x 3 K values at seed 42/n_init 20. Outlier scenarios exclude M>P99 customers or the pre-existing known cancellation candidate flag; each has fixed-main-scaler and refitted-same-type-pipeline versions. The main data, RFM and pipeline stay unchanged. Preprocessing comparisons use the saved Module 2 log-all/robust pipelines and an independent raw StandardScaler. ARI compares with full-model reference labels restricted to the same remaining customers. Own-space silhouette, DB and WCSS cannot rank different preprocessing geometries; main-space columns compare both labelings on identical customers in the reference geometry, which favors that geometry. This is not a multi-seed, temporal or bootstrap test. sensitivity_profiles.csv and sensitivity_profile_changes.csv use aligned IDs and the retained-customer/value population as denominators.

PCA is fit once on all main features. Three components are retained for checks; plots display PC1/PC2 only. K-Means labels and evaluation remain fitted in the original 3D space. pca_variance.csv reports variance retention, pca_components.csv the axis coefficients, and pca_centroids.csv projected centers. Customer coordinates remain local.

Baseline uses 3 score levels per R/F/M and the existing 5 descriptive rules, without creating a 5-level score. baseline_k*_counts/row_pct/column_pct.csv provide three explicit denominators; ARI/NMI are partition agreement, not accuracy against ground truth. Figures seg_08...11 annotate aggregated measurements. sensitivity_pca_baseline_findings.md records quantitative observations and a provisional proposal for user review. The user approved K=3 with the existing main preprocessing; final customer labels are exported. Approved business names and action proposals are recorded in Part 12.


## Approved primary model — Part 11

User-approved K=3, reference seed 42, n_init=20, unchanged raw R/log1p F/M/StandardScaler and all 4,334 customers. The existing reference model is promoted without refitting or relabeling. final_model_selection.json records the decision; final_cluster_profiles.csv provides raw RFM evidence. data/processed/customer_segments.csv contains CustomerID, RFM, primary cluster_id and baseline/review context; the latter are not model features. models/segmentation/rfm_kmeans_final.joblib contains fitted preprocessing, fitted model, raw/transformed feature orders and decision metadata. Notebook 05 demonstrates reload/predict with a named transformed DataFrame and verifies identical labels.

K=2 remains broad analysis; K=8 detailed analysis with its sensitivity caveats; K=4–7 remain experimental references. They are independent fits, not nested subdivisions of K=3. Primary reports use only K=3. Technical IDs 0–2 have no inherent ranking. Approved business names and action proposals are recorded in Part 12. Final customer/model outputs remain local under the established Git ignore policy.

## Approved segment names and actions — Part 12

segment_definitions.json records the user-approved Vietnamese names for K=3 IDs 0/1/2. segment_actions.csv contains the nine approved action proposals. They are not executed campaigns or validated effects. Customer/profile exports include segment_name; the fitted model and all customer cluster IDs are unchanged. The bundle contains the same mapping and definitions. Expiry-based repurchase reminders require product/batch shelf-life and the applicable reference date; an estimated consumption cycle can support an estimated replenishment date, but purchase date alone does not establish actual expiry. Voucher thresholds, amounts, budgets and timing have not been invented. Names do not propagate to independent K=2/8 labels.
