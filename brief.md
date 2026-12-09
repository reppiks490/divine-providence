# ICARUS research brief

Latest cycle: **complete** at 2026-12-09T20:51:14.660890Z

Memory holds 112 source/protocol experiments: 103 rejected, 7 development watch, 2 unsuitable sources, 0 interrupted computations.

This cycle tested 2 sources; 302 remain queued. 104 exact-context sources were remembered.

155 official announcements retained with first-observation times. Their market effects remain untested.

56 cross-source alignment diagnostics retained. Only exact shared unique timestamps and past row lags are allowed; missing alignment is recorded.

## Challenges and competing explanations

Lagged bar features compete against training prevalence and four existing model families. A circular-shift control challenges alignment; moving-block uncertainty challenges sampling luck; higher costs challenge friction assumptions; time slices challenge stability; fixed feature ablation challenges dependence on the return family. All reuse development evidence.

- **NASDAQ_DLY_NDX, 10T.csv** — rejected; selected development model: extra_trees. Reasons: auc, fold_pass_rate, selected_model_negative_control_failed, development_block_uncertainty_includes_loss, five_times_cost_stress_failed, development_time_slice_loss, fixed_feature_family_ablation_failed. Source SHA256 `c6fe38f03ce1c696159888ae0825334d7c7f22db2599e47701e1a25efbf9b3be`.
- **BATS_MSFT, 8.csv** — rejected; selected development model: hist_gradient_boosting. Reasons: brier_improvement, fold_pass_rate, selected_model_negative_control_failed, development_block_uncertainty_includes_loss, five_times_cost_stress_failed, development_time_slice_loss. Source SHA256 `e222380c01e4dab3e9158a7781751592819806dc144e4f24fcef6dcbdbdf6763`.

## Authority and limits

Historical development paper proxy only. Filename symbol identity is unverified; chart prices are not execution fills. The protected tail is reserved, with no validation, promotion or broker orders. No event-price causality or live engine state is observed. A watch entry is a research lead, not a confirmed edge.

[Cycle evidence](https://github.com/reppiks490/divine-providence/actions/runs/48401974495)
