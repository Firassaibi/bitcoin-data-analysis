# Exploring Bitcoin transaction flows

How large were the transfers in a day of Bitcoin activity, and which transfers dominate an hourly network? This project lets data analysts examine those questions with a PySpark notebook and a Flask graph explorer.

**20 October 2019.** The saved notebook counts **575,632 transaction rows** and finds a maximum of **19,014,727,222,527 satoshis** in the daily snapshot. The aggregation reads `VALUE_SATOSHI` directly. [Inspect the notebook and its saved outputs](Firas.ipynb).

To check the maximum against the small JSON export from the repository root, run this with Python. It reads ten exported rows. Recomputing the full daily count requires the daily Parquet snapshot.

```sh
python -c "import json, pathlib; p = next(pathlib.Path('Test').rglob('part-*.json')); print(max(json.loads(line)['VALUE_SATOSHI'] for line in p.open()))"
```

Expected output: `19014727222527`.

![Cumulative net balance across addresses in the daily snapshot](static/assets/images/section2/image2.png)

The notebook sorts addresses by their net balance in the snapshot. The diagonal shows how the curve would look if every address contributed equally.

## Explore an hour in the web app

1. Create and activate a Python virtual environment. From the repository root, run `python -m pip install -r requirements.txt`.
2. Put ORBITAAL hourly edge snapshots under `data/SNAPSHOT/EDGES/hour/`. The loader expects the original names matching `orbitaal-snapshot-date-YYYY-MM-DD-HH-*.snappy.parquet`, a numeric final file identifier, and the fields `SRC_ID`, `DST_ID`, `VALUE_SATOSHI` and `VALUE_USD`.
3. Run `python app.py`, open the [local app](http://127.0.0.1:5000), and choose a date and hour covered by your files. The app checks for Parquet files at startup.

The [hourly analysis](core/section3/route_section3.py) computes summary statistics over every loaded row. It sorts by value and keeps up to 1,000 rows to draw the graph. That keeps the view readable and gives large transfers more visibility than small ones.

## Reproducing the notebook

Run Jupyter from the repository root with a PySpark-compatible Java runtime. In addition to the web requirements, the notebook imports pandas, NumPy, Matplotlib, SciPy, PyArrow, seaborn, Plotly, Dash and dash-bootstrap-components. The path cell lists five required Parquet inputs: the day and year snapshots, stream graph, node table and instances. The final Dash cell also reads `data/fichier.csv/fichier1.csv`. These inputs are absent from the clone. The saved figures and tables can be reviewed on GitHub.

[Project presentation](projet_bitcoin_diapo.pdf) · [Individual report](Rapportindividuellifprojet_SAIBI_MOHAMED.pdf) · [Graph pipeline](Diagram.md)
