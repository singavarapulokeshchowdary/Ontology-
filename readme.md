# Scottish Whisky Ontology and Knowledge Graph

CMM304 Knowledge Modelling and Reasoning (RGU, 2026-27). An OWL 2 DL ontology and knowledge graph linking Scotch whiskies to distilleries, regions, cask types and flavour profiles, with a reasoner that classifies whiskies as peated, sherry-casked, aged and more, plus a Flask web app with full CRUD.

Marking branch: `main`. The module coordinator (David Corsar) has been added as a collaborator.

## Repository layout

| Path | Contents |
|------|----------|
| `stage-1-specification.md`, `stage-1/` | Specification and the two diagrams |
| `stage-2-implementation.md`, `stage-2/` | `whisky-ontology.ttl`, `whisky-data.ttl`, `whisky-kg.ttl`, `build_kg.py`, `data/` CSV files, `images/` |
| `stage-3-evaluation.md`, `stage-3/` | Query result screenshots in `images/` |
| `stage-4-webapp.md`, `stage-4/` | `app.py`, `templates/`, `images/` |
| `reflective-statement.md` | Reflection and AI audit log |

## Prerequisites

1. Python 3.10 or newer.
2. Apache Jena Fuseki (download from https://jena.apache.org/download/ and unzip it).
3. Protégé 5.x (only needed to view the ontology and run the HermiT reasoner).

Install the Python libraries from the repository root:

```
pip install -r requirements.txt
```

## 1. Start Fuseki and load the data

1. Open a terminal in the unzipped Fuseki folder and run `fuseki-server.bat` (Windows) or `./fuseki-server` (Mac/Linux).
2. Open http://localhost:3030 in a browser.
3. Click **Manage datasets**, then **New dataset**. Set the dataset name to `whisky`, choose **Persistent (TDB2)**, and click **Create dataset**.
4. On the `whisky` dataset, click **add data**, choose **select files**, pick `stage-2/whisky-kg.ttl`, and click **upload all**. Wait for the "triples" success message.
5. Check the load: open the **query** tab, run the query below, and confirm the count matches the number of triples in `whisky-kg.ttl` (968 in the current build).

```sparql
SELECT (COUNT(*) AS ?triples) WHERE { ?s ?p ?o }
```

To start again from a clean dataset, delete the `whisky` dataset on the Manage datasets page, recreate it and upload the file again.

## 2. (Optional) Rebuild the knowledge graph

From `stage-2/`, run:

```
python build_kg.py
```

This reads `whisky-ontology.ttl` and `data/*.csv`, validates them, and rewrites `whisky-data.ttl` and `whisky-kg.ttl`. Reload `whisky-kg.ttl` into Fuseki afterwards.

## 3. Run the web application

1. Make sure Fuseki is running with the `whisky` dataset loaded.
2. From the repository root:

```
cd stage-4
python app.py
```

3. Open http://127.0.0.1:5000.
4. Test the four CRUD operations: search and open a whisky (Read), click **+ Add whisky** (Create), open a whisky and click **Edit** (Update), and click **Delete** (Delete).
5. Verify a change in Fuseki's query tab, replacing the ID with the whisky you changed:

```sparql
PREFIX wh: <https://github.com/singavarapulokeshchowdary/Ontology-/whisky#>
SELECT * WHERE { wh:WHISKY25 ?p ?o }
```

## 4. Test the competency queries

1. In Fuseki, open the `whisky` dataset and the **query** tab.
2. Copy any query from `stage-3-evaluation.md` (I1 to I14), paste it in, and click the play button.
3. Compare the result with the screenshot in `stage-3/images/`.

## 5. View the ontology and run the reasoner

1. In Protégé, choose **File > Open** and select `stage-2/whisky-ontology.ttl` to see the classes and axioms.
2. To see inferences, open `stage-2/whisky-kg.ttl`, choose **Reasoner > HermiT**, then **Reasoner > Start reasoner**.
3. In the **Individuals by class** tab, select a whisky such as The Macallan 18 Sherry Oak and look at its inferred types (highlighted in yellow).
