# RFM outputs

Module 2: approved three-level tie-preserving baseline with descriptive priority rules. Main preprocessing logs F/M, retains R in days, then fits StandardScaler. Log R and RobustScaler are comparisons for the next module. All 4,334 customers remain; outliers are flagged, not removed.

Main files in data/processed/: customer_rfm.csv (original units), customer_rfm_baseline.csv (selected scores/groups), customer_rfm_features.csv (three transformed features). baseline_profile.csv and baseline_score_boundaries.csv are aggregate reports. models/rfm_feature_pipeline.joblib preserves the fitted transformation and scaler; fit snapshot is 2011-12-10. Models and customer tables are ignored by Git.

Only three-level RFM scoring is used. Feature files named candidate or comparison refer to log/scaler diagnostics, not scoring alternatives. Figures rfm_*.png include numeric labels. No clustering has been run. Pipeline choice can be challenged in Module 3 using cluster stability, sensitivity and interpretability.
