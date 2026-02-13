# Trader Performance vs Market Sentiment (Hyperliquid)

## Objective
Analyze how Bitcoin Fear/Greed sentiment relates to trader behavior and realized performance on Hyperliquid, and derive actionable trading rules.

## Data
- Fear/Greed index (daily): 2018-02-01 onward (used dates overlapping trade period)
- Hyperliquid trades: 55,119 rows, 16 columns, timestamp range ~2023-11-14 to 2025-06-15 (UTC)

## Methodology (Daily Alignment)
1) Parsed trade timestamps (epoch ms) to UTC and bucketed to daily `trade_date`.
2) Aggregated trade-level data to:
   - Day-level metrics (market-wide)
   - Account-day metrics (per trader per day)
3) Merged sentiment by `trade_date` and compared Fear vs Greed using robust statistics (medians) and permutation tests.

## Key Metrics
- Performance: daily realized PnL (sum of Closed PnL), win rate (share of trades with positive Closed PnL)
- Behavior: trades/day, median trade size (USD), long/short ratio (proxy)

## Findings (3 insights)
1) **High exposure traders are most sentiment-sensitive.**
   - Evidence: `segment_perf_size.png` + `insight_metrics.csv` (Fear–Greed median PnL delta: HighSize=[X], LowSize=[Y])
   - Implication: sentiment acts as a risk regime switch for this segment.

2) **Trade frequency changes with sentiment (mainly for Frequent traders).**
   - Evidence: `segment_behavior_trades_freq.png` + `segment_summary.csv`
   - Implication: sentiment helps decide when to be active.

3) **Consistent winners are more robust across regimes.**
   - Evidence: `segment_perf_consistency.png`
   - Implication: segment-specific rules beat one-size-fits-all.

## Actionable Strategy Rules
1) **Risk throttle for HighSize accounts:** On Fear days, cap exposure to ~50–70% of typical size (reduce downside in high-risk regime).
2) **Activity gating:** Allow Frequent traders to increase activity only in their historically stronger regime; keep Infrequent traders steady.

## Limitations
- Observational correlation only (no causal claims).
- Leverage not explicitly available; used size-based proxies.
- Closed PnL captures realized performance only (unrealized not included).
