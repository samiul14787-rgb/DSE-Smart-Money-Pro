# DSE Smart Money Pro

বাংলা responsive browser dashboard for screening DSE shares using StockChartBD daily OHLCV history.

## GitHub Pages deployment
1. Upload all files in this folder to the root of `samiul14787-rgb/DSE-Smart-Money-Pro`.
2. In GitHub, open **Settings → Pages**.
3. Under **Build and deployment**, select **GitHub Actions** if it is not already selected.
4. Push to the `main` branch. The workflow publishes the static dashboard.

## Data and limitations
- The dashboard requests the StockChartBD public API from the visitor's browser. It is not a server-side daily batch scanner.
- The dashboard's current scanner reads daily historical OHLCV, not one-minute/intraday quotes.
- The API's documented rate limit is 120 requests per hour per IP. Scan in batches; the dashboard includes batch controls.
- StockChartBD API availability, CORS policy, schema and data quality are outside this project's control. If the API changes or blocks browser requests, scanning may fail.
- Wyckoff/VSA labels are OHLCV-based heuristics, not confirmed institutional order-flow data.
- Signals are screening indicators, not investment advice or guaranteed trade calls. Verify prices and liquidity before placing orders.
- No API keys or secrets are needed in this static Pages version. Do not commit private credentials.

Data source attribution: StockChartBD Public API; DSE Intelligence / dsebd.org.


## Advanced UI update
- Adds EMA 20 and EMA 50 overlays on the selected candlestick chart.
- Adds EMA trend values and a Stable Accumulation candidate filter using available daily/weekly OHLCV-derived indicators.
- Adds DSEX, sector, company holding and news panels that explicitly disclose when a verified data feed is not connected.
- This remains a static GitHub Pages front end. It does not add a backend scheduler, licensed intraday feed, or automatic 400+ share full-market refresh.
- Weekly EMA50 is only reported when at least 50 weekly candles are available; otherwise it is shown as unavailable.
