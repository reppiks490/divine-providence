# ICARUS research brief

Latest cycle: **complete** at 2026-12-22T13:57:24.394452Z

Memory holds 136 source/protocol experiments: 127 rejected, 7 development watch, 2 unsuitable sources, 0 interrupted computations.

This cycle tested 2 sources; 278 remain queued. 128 exact-context sources were remembered.

182 official announcements retained with first-observation times. Their market effects remain untested.

68 cross-source alignment diagnostics retained. Only exact shared unique timestamps and past row lags are allowed; missing alignment is recorded.

## Challenges and competing explanations

Lagged bar features compete against training prevalence and four existing model families. A circular-shift control challenges alignment; moving-block uncertainty challenges sampling luck; higher costs challenge friction assumptions; time slices challenge stability; fixed feature ablation challenges dependence on the return family. All reuse development evidence.

- **BATS_BRK.B, 61.csv** — rejected; selected development model: hist_gradient_boosting. Reasons: brier_improvement, fold_pass_rate, selected_model_negative_control_failed, development_block_uncertainty_includes_loss, five_times_cost_stress_failed, development_time_slice_loss. Source SHA256 `86fa062cd7ae1c049131140e722824fdb9d67c6977411544c22a8a071a88a843`.
- **BATS_AAPL, 2.csv** — rejected; selected development model: extra_trees. Reasons: fold_pass_rate, selected_model_negative_control_failed, development_block_uncertainty_includes_loss, five_times_cost_stress_failed, development_time_slice_loss, fixed_feature_family_ablation_failed. Source SHA256 `b3b2d287854324213c2d12185ce294ca92513dffbf84b9d3b9cdc6e680562191`.

## Authority and limits

Historical development paper proxy only. Filename symbol identity is unverified; chart prices are not execution fills. The protected tail is reserved, with no validation, promotion or broker orders. No event-price causality or live engine state is observed. A watch entry is a research lead, not a confirmed edge.

[Cycle evidence](https://github.com/reppiks490/divine-providence/actions/runs/51075099767)
