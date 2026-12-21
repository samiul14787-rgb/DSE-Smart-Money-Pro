# DSE Smart Money Pro Premium v4.0 — Free GitHub setup

## Upload
Upload/replace these paths in your existing repository (default branch `main`):
- `index.html`
- `scripts/daily_scan.py`
- `.github/workflows/dse-eod.yml`
- `.github/workflows/pages.yml` (replace the old file; remove any stray `here` text)

Keep the `data/` folder. GitHub Actions will create the JSON snapshots.

## Enable
1. Repository → Settings → Pages → Source: **GitHub Actions**.
2. Actions tab → enable workflows if GitHub asks.
3. Run **DSE EOD Data Collector** manually four times with shard 0, 1, 2, 3 for initial data, one run at a time.
4. The scheduled jobs then run at 09:15, 10:15, 11:15, 12:15 UTC, Sunday–Thursday (Bangladesh working-week schedule; check exchange holidays).
5. Open the Pages URL and tap **Cloud Data Refresh**.

## Important data limits
- StockChartBD documents a public read-only API with 120 requests/hour/IP, no key, daily price history and up to 1000 rows. This project spreads 413-company history calls across four scheduled shards. See https://www.stockchartbd.com/developers.php
- A GitHub Actions runner IP is not guaranteed to remain constant; the provider's IP-based quota may still vary. A 429 means stop/retry later, not loop requests.
- DSEX and Sector endpoint snapshots are collected where possible, but this build does not yet compute verified DSEX technical indicators or full sector money-flow ranks from validated historical series.
- Shareholding disclosure and company news are not automatically populated here; those panels must remain pending until source records and dates are verified.
- No Confirmed BUY is issued because DSEX/sector market gate is still UNKNOWN.
- This is EOD/daily data, not a live one-minute feed. No guaranteed investment returns. Verify values with DSE/broker before trading.
- Credit the data source as **DSE Intelligence** and **dsebd.org**, as requested in StockChartBD API terms.
