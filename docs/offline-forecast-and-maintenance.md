# Offline maintenance and forecast checks

This tranche preserves the accepted stationary-camera visual direction and
fictional-only data boundary. The morning cyclist now has a separate helmet,
torso, hands, frame, wheels and alternating pedal positions. Sprite drawing is
deterministic. No live render or owner review is required for the unit tests.

## Forecast prototype

`forecast.py` supports one-step predictions on equally spaced nonnegative
counts. Compare last observation, trailing mean and linear trend on identical
eligible targets with `compare`. Missing values break continuity. Negative
trend predictions are clipped at zero. Walk-forward tests use only observations
available before each target. Empirical intervals use past absolute errors
and require a minimum calibration sample. Nominal coverage is not guaranteed.
`interval_backtest` reports held-out coverage and interval width by origin.

This is a fictional research utility, not a production forecast or permission
to use real API data. No multi-step forecast, automatic publication or live
data adapter is enabled. Run `python -m unittest test_forecast`.

## Quota contract

The offline store now recognizes playlistItems.list in the ordinary quota
bucket, alongside channels.list and videos.list. Search remains a separate
bucket. Reservations are persisted and failures do not refund attempts. Run
`python -m unittest test_quota_endpoints test_acquisition test_cyclist`.

The Google application was submitted on 2026-12-22. The acknowledgment
invited withdrawal only if generic upload guidance resolved the request;
it did not grant or deny the derived-metrics request. No withdrawal was sent.
Live collection, storage of real statistics and publishing remain disabled.

## Project fixture integration
`python forecast_fixture.py` evaluates the built-in Metricon fixture across
18 fictional entities and 45 metric series. Tests check identical target
indices, deterministic results, missing subscriber counts and interval
evaluation. The fixture contains only four daily observations per entity,
so the two-point window and two-error interval calibration are smoke tests,
not evidence of forecast skill. Use longer independent test series for
meaningful calibration before considering a production forecast.
