# Exploring Bitcoin transaction flows

This project helps data analysts explore the Bitcoin payment network at two scales: a Flask app for one hour and a PySpark notebook for one day.

**Try one real hour.** For **23 September 2017, 06:00**, the explorer loads **17,017 payment edges** connecting **10,475 nodes**. It ranks the edges by value and draws the largest 1,000. [Run this example](#run-the-hourly-explorer) or [inspect the daily notebook](Firas.ipynb).

## Run the hourly explorer

From the repository root, activate a Python virtual environment and run:

```sh
python -m pip install -r requirements-web.txt
python examples/fetch_hour.py
python app.py
```

Open the [single-hour explorer](http://127.0.0.1:5000/single), enter **2017-09-23**, select **06:00** and click **Analyze Network**. The total value displayed for that hour is **5,307,936,575,601 satoshis**. The graph shows the highest-value edges, so smaller payments are underrepresented. Summary statistics use the full hour.

The setup script reads the first 2 MiB of the published archive, checks the SHA-256 digest and places one Parquet file in `data/SNAPSHOT/EDGES/hour/`. It requires internet access on the first run. For additional hours, keep the original filenames in the same directory. [ORBITAAL data and authors](https://zenodo.org/records/12581515) · [Graph implementation](core/section3/route_section3.py)

## Inspect the saved daily analysis

For **20 October 2019**, the notebook counts **575,632 snapshot rows**. Its largest edge has a value of **19,014,727,222,527 satoshis**. Snapshot rows can aggregate multiple payments between a pair of nodes over the time window.

To check the maximum against the ten-row export with Python alone:

```sh
python -c "import json, pathlib; p = next(pathlib.Path('Test').rglob('part-*.json')); print(max(json.loads(line)['VALUE_SATOSHI'] for line in p.open()))"
```

Expected output: `19014727222527`.

![Cumulative net flow among the top 100 node IDs by daily net flow](static/assets/images/section2/image2.png)

The curve covers the **100 highest net flows** in the notebook's filtered daily snapshot. For each node the notebook subtracts the amount sent from the amount received during that day. This measures a flow over a time window.

## Reproducing the notebook

Run `python -m pip install -r requirements-notebook.txt` in an environment with Java compatible with your PySpark version, then `python -m jupyterlab Firas.ipynb` from the repository root. Read the cells in order. The input-path cell names five required Parquet inputs: day and year snapshots, the stream graph, the node table and a project-specific instances file. The hourly example supplies a separate dataset.

The last dashboard uses the profiled transactions from the earlier Spark cells when the optional legacy export `data/fichier.csv/fichier1.csv` is absent. The saved figures and tables remain available for review without these inputs.

[Project presentation](projet_bitcoin_diapo.pdf) · [Individual report](Rapportindividuellifprojet_SAIBI_MOHAMED.pdf) · [Graph pipeline](Diagram.md)
