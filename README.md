# DSE Smart Money Pro – Advanced Scanner

বাংলা responsive browser dashboard for screening DSE shares using StockChartBD daily OHLCV history.

**New in this build**
- Supply & Demand Zone detection (swing high/low + volume expansion)
- Near Demand / Near Supply filters and dedicated tab
- Chart overlay for Demand (green) and Supply (red) zones
- Stable Accumulation + Zone confluence
- Modern dark UI with tabs, score bars, live metrics
- Sector ranking from scanned constituents
- Honest “unavailable” panels for Holding & News (no fake data)

## GitHub Pages deployment
1. Upload all files in this folder to the root of `samiul14787-rgb/DSE-Smart-Money-Pro`.
2. In GitHub, open **Settings → Pages**.
3. Under **Build and deployment**, select **GitHub Actions** if it is not already selected.
4. Push to the `main` branch. The workflow publishes the static dashboard.

## How to use
1. Open the page (or open `index.html` locally).
2. Click **ডেটা লোড + স্ক্যান** — loads company list + first ~100 shares.
3. Use **পরের ১০০ শেয়ার** for the next batch (API rate limit ≈ 120 req/hour/IP).
4. Click any symbol for chart + EMA20/50 + Supply/Demand zones.
5. Filter: BUY / WATCH / SELL / STABLE ACCUMULATION / Near Demand / Near Supply.

## Supply & Demand logic
- **Demand zone**: swing low + bullish reaction + volume ≥ ~1.25× average → green band on chart.
- **Supply zone**: swing high + bearish reaction + volume ≥ ~1.25× average → red band on chart.
- **Near zone**: price within ≈ 3.5% of zone (or inside). Tagged Fresh / Tested.
- Score gets a small boost near demand and a penalty near supply.

## Data and limitations
- Browser calls StockChartBD public API (not an official DSE live feed).
- Daily OHLCV only — not 1-minute/intraday.
- Rate limit ≈ 120 requests/hour/IP; scan in batches.
- Wyckoff/VSA and zones are OHLCV heuristics, not true order-flow.
- Shareholding & company news panels stay unavailable until a verified endpoint exists (no fabricated numbers).
- Signals are educational screening tools, not investment advice.

Data source: StockChartBD Public API; DSE Intelligence / dsebd.org.
