# ICARUS research brief

Latest cycle: **complete** at 2026-12-31T14:28:33.685588Z

Memory holds 152 source/protocol experiments: 142 rejected, 8 development watch, 2 unsuitable sources, 0 interrupted computations.

This cycle tested 2 sources; 262 remain queued. 144 exact-context sources were remembered.

185 official announcements retained with first-observation times. Their market effects remain untested.

76 cross-source alignment diagnostics retained. Only exact shared unique timestamps and past row lags are allowed; missing alignment is recorded.

## Challenges and competing explanations

Lagged bar features compete against training prevalence and four existing model families. A circular-shift control challenges alignment; moving-block uncertainty challenges sampling luck; higher costs challenge friction assumptions; time slices challenge stability; fixed feature ablation challenges dependence on the return family. All reuse development evidence.

- **CME_MINI_DL_ES1!, 1S 4.csv** — rejected; selected development model: logistic. Reasons: auc, brier_improvement, fold_pass_rate, selected_model_negative_control_failed, development_block_uncertainty_includes_loss, five_times_cost_stress_failed, development_time_slice_loss, fixed_feature_family_ablation_failed. Source SHA256 `7dedf021d75d3fcddba677bb9b532402c9749f65934c5ec43c9810ba10fe9d70`.
- **NASDAQ_DLY_NDX, 2.csv** — rejected; selected development model: random_forest. Reasons: selected_model_negative_control_failed, development_block_uncertainty_includes_loss, five_times_cost_stress_failed, development_time_slice_loss, fixed_feature_family_ablation_failed. Source SHA256 `d89523f8b0d83580b64a22f3d7809eef998d8748e92c8ad1546028ab6ac96672`.

## Authority and limits

Historical development paper proxy only. Filename symbol identity is unverified; chart prices are not execution fills. The protected tail is reserved, with no validation, promotion or broker orders. No event-price causality or live engine state is observed. A watch entry is a research lead, not a confirmed edge.

[Cycle evidence](https://github.com/reppiks490/divine-providence/actions/runs/52981543163)
