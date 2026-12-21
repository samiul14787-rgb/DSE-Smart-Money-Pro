# DSE Smart Money Pro — Advanced v3.0

Responsive browser dashboard for DSE daily/weekly swing screening (5–10 days).

## Install / deploy
1. Extract this ZIP.
2. Upload `index.html`, `README.md`, and `.github/workflows/pages.yml` to the root of `samiul14787-rgb/DSE-Smart-Money-Pro`.
3. GitHub → Settings → Pages → Build and deployment → GitHub Actions.
4. Push to `main`; open the Pages URL.

## Included
- Daily + weekly EMA20/50, RSI and MFI; RVOL; breakout filter.
- Strict Confirmed BUY gate: daily+weekly EMA trend, RSI >50, MFI >50, RVOL >=1.5, resistance breakout, no nearby supply, adequate and fresh data. DSEX/sector context is not verified in this free frontend build, so market risk remains UNKNOWN and BUY confidence is not represented as certain.
- Smart Money score (rule-based, not probability), stable accumulation watch, demand/supply zones.
- Universe scan in batches with browser cache, manual continue, stop, CSV export.
- Portfolio/watchlist tracker stored locally in the browser.
- Alert list: golden cross, RSI above 50, volume spike, sell/weakness.
- Holding and news panels explicitly show unavailable until verified disclosure/news sources are integrated.

## Data limits / important
- Uses StockChartBD public JSON endpoints: `?endpoint=companies` and `?endpoint=history&symbol=...&limit=220`.
- This is not an official DSE feed and is not a 1-minute live feed.
- Provider limit reported in earlier project documentation is about 120 requests/hour/IP. This build batches up to 90 per run and spaces requests, but actual limits and endpoint behavior must be confirmed. HTTP 429 requires waiting; do not repeatedly click scan.
- The scanner requires at least 60 daily candles. Weekly candles are aggregated from daily data.
- Holding disclosures, PSI/news, DSEX history/volume, and sector constituents are not connected in this build. The app deliberately does not invent them.
- Supply/demand and accumulation are OHLCV heuristics, not true institutional order flow.
- Portfolio data uses localStorage and does not sync across devices.
- No guarantee of returns. Verify data, liquidity, price limits, corporate actions, and execution with DSE/broker before placing orders.
