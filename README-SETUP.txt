DSE Smart Money Pro real-data UI patch

Replace in your GitHub main branch:
1) index.html
2) .github/workflows/dse-eod.yml
3) .github/workflows/pages.yml

Keep your existing scripts/daily_scan.py unchanged for this patch and keep the data/ folder.
After upload, Actions -> DSE EOD Data Collector -> Run workflow. Run shard 0, wait until completed, then 1, 2, 3 one by one.
Dashboard reads data/scan-shard-0.json ... scan-shard-3.json. If no snapshots exist, it shows NO SNAPSHOT, not demo prices.
StockChartBD documents 120 requests/hour/IP. Stop and retry later on HTTP 429.
DSEX technical analysis, sector ranking, holding disclosure and news remain pending until verified series/dated records are integrated. Confirmed BUY remains disabled.
Source credit: DSE Intelligence / dsebd.org. This is EOD, not minute-by-minute live data.
