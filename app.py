# connection to the local Fuseki dataset and shared prefixes
import re
from decimal import Decimal, InvalidOperation
import requests
from flask import Flask, render_template, request, redirect, url_for, flash

app = Flask(__name__)
app.secret_key = "whisky-dev"
FUSEKI = "http://localhost:3030/whisky"
WH = "https://github.com/singavarapulokeshchowdary/Ontology-/whisky#"
PREFIX = (f"PREFIX wh: <{WH}>\n"
          "PREFIX owl: <http://www.w3.org/2002/07/owl#>\n"
          "PREFIX rdfs: <http://www.w3.org/2000/01/rdf-schema#>\n"
          "PREFIX xsd: <http://www.w3.org/2001/XMLSchema#>\n")


# run a SELECT and flatten the JSON into a list of plain dicts
def select(q):
    r = requests.post(FUSEKI + "/sparql", data={"query": PREFIX + q},
                      headers={"Accept": "application/sparql-results+json"})
    r.raise_for_status()
    return [{k: v["value"] for k, v in b.items()} for b in r.json()["results"]["bindings"]]


# run a SPARQL update against the dataset
def update(u):
    r = requests.post(FUSEKI + "/update", data={"update": PREFIX + u})
    r.raise_for_status()


# escape a string so it is safe inside a SPARQL literal
def lit(s):
    return '"' + s.replace("\\", "\\\\").replace('"', '\\"').replace("\n", " ") + '"'


def safe_id(s):
    if not re.fullmatch(r"[A-Za-z0-9_]+", s):
        raise ValueError("Bad identifier: " + s)
    return s


# turn the submitted form into the triples for one whisky
def build_triples(wid, f):
    name = f["name"].strip()
    if not name:
        raise ValueError("Name is required")
    if f["type"] not in ("SingleMalt", "BlendedWhisky", "GrainWhisky"):
        raise ValueError("Bad whisky type")
    if f["peat"] not in ("Unpeated", "Light", "Medium", "Heavy"):
        raise ValueError("Bad peat level")
    try:
        abv = Decimal(f["abv"])
    except InvalidOperation:
        raise ValueError("ABV must be a number")
    t = [f"wh:{wid} a owl:NamedIndividual , wh:{f['type']} ;",
         f"  rdfs:label {lit(name)}@en ; wh:whiskyName {lit(name)} ;",
         f"  wh:abv \"{abv}\"^^xsd:decimal ; wh:peatLevel {lit(f['peat'])} ;",
         f"  wh:producedBy wh:{safe_id(f['distillery'])} ."]
    if f.get("age", "").strip():
        t.append(f"wh:{wid} wh:ageYears {int(f['age'])} .")
    for c in f.getlist("casks"):
        t.append(f"wh:{wid} wh:maturedIn wh:{safe_id(c)} .")
    for fl in f.getlist("flavours"):
        t.append(f"wh:{wid} wh:hasFlavour wh:{safe_id(fl)} .")
    return "\n".join(t)


# options for the form dropdowns, read from the graph
def options():
    d = select("SELECT ?id ?name WHERE { ?d a wh:Distillery ; wh:distilleryName ?name . "
               "BIND(STRAFTER(STR(?d),'#') AS ?id) } ORDER BY ?name")
    c = select("SELECT DISTINCT ?id WHERE { ?x a ?t . ?t rdfs:subClassOf* wh:CaskType . "
               "BIND(STRAFTER(STR(?x),'#') AS ?id) } ORDER BY ?id")
    f = select("SELECT DISTINCT ?id WHERE { ?x a wh:FlavourProfile . "
               "BIND(STRAFTER(STR(?x),'#') AS ?id) } ORDER BY ?id")
    return d, c, f


# everything we know about one whisky
def get_whisky(wid):
    wid = safe_id(wid)
    rows = select(f"""SELECT ?name ?age ?abv ?peat ?type ?did ?dist ?region WHERE {{
      wh:{wid} wh:whiskyName ?name ; wh:abv ?abv ; wh:peatLevel ?peat ; wh:producedBy ?d ; a ?t .
      FILTER(?t IN (wh:SingleMalt, wh:BlendedWhisky, wh:GrainWhisky))
      ?d wh:distilleryName ?dist ; wh:locatedIn ?r .
      BIND(STRAFTER(STR(?t),'#') AS ?type) BIND(STRAFTER(STR(?d),'#') AS ?did)
      BIND(STRAFTER(STR(?r),'#') AS ?region)
      OPTIONAL {{ wh:{wid} wh:ageYears ?age }} }}""")
    if not rows:
        return None
    w = rows[0]
    w["id"] = wid
    w["casks"] = [r["x"] for r in select(f"SELECT ?x WHERE {{ wh:{wid} wh:maturedIn ?c . BIND(STRAFTER(STR(?c),'#') AS ?x) }}")]
    w["flavours"] = [r["x"] for r in select(f"SELECT ?x WHERE {{ wh:{wid} wh:hasFlavour ?c . BIND(STRAFTER(STR(?c),'#') AS ?x) }}")]
    return w


# list all whiskies, with optional name search
@app.route("/")
def index():
    q = request.args.get("q", "").strip().lower()
    flt = f"FILTER(CONTAINS(LCASE(?name), {lit(q)}))" if q else ""
    rows = select(f"""SELECT ?id ?name ?age ?abv ?peat ?dist ?region WHERE {{
      ?w wh:whiskyName ?name ; wh:abv ?abv ; wh:peatLevel ?peat ; wh:producedBy ?d .
      ?d wh:distilleryName ?dist ; wh:locatedIn ?r .
      BIND(STRAFTER(STR(?w),'#') AS ?id) BIND(STRAFTER(STR(?r),'#') AS ?region)
      OPTIONAL {{ ?w wh:ageYears ?age }} {flt} }} ORDER BY ?name""")
    return render_template("index.html", rows=rows, q=q)


# detail page for one whisky
@app.route("/whisky/<wid>")
def detail(wid):
    w = get_whisky(wid)
    if not w:
        flash("Whisky not found")
        return redirect(url_for("index"))
    return render_template("detail.html", w=w)


# next free WHISKYnn identifier
def next_id():
    ids = select("SELECT ?id WHERE { ?w wh:whiskyName ?n . BIND(STRAFTER(STR(?w),'#') AS ?id) }")
    nums = [int(m.group(1)) for r in ids if (m := re.fullmatch(r"WHISKY(\d+)", r["id"]))]
    return "WHISKY%02d" % (max(nums, default=0) + 1)


# create a new whisky
@app.route("/add", methods=["GET", "POST"])
def add():
    d, c, f = options()
    if request.method == "POST":
        try:
            wid = next_id()
            update("INSERT DATA {\n" + build_triples(wid, request.form) + "\n}")
            flash("Added " + request.form["name"])
            return redirect(url_for("detail", wid=wid))
        except (ValueError, requests.RequestException) as e:
            flash(str(e))
    return render_template("form.html", w=None, dists=d, casks=c, flavours=f)


# edit an existing whisky
@app.route("/edit/<wid>", methods=["GET", "POST"])
def edit(wid):
    wid = safe_id(wid)
    d, c, f = options()
    if request.method == "POST":
        try:
            clear = (f"DELETE {{ wh:{wid} ?p ?o }} WHERE {{ wh:{wid} ?p ?o . FILTER(?p IN (wh:whiskyName, "
                     "wh:ageYears, wh:abv, wh:peatLevel, wh:producedBy, wh:maturedIn, wh:hasFlavour, rdfs:label)) } ;\n"
                     f"DELETE {{ wh:{wid} a ?t }} WHERE {{ wh:{wid} a ?t . "
                     "FILTER(?t IN (wh:SingleMalt, wh:BlendedWhisky, wh:GrainWhisky)) } ;\n")
            update(clear + "INSERT DATA {\n" + build_triples(wid, request.form) + "\n}")
            flash("Updated " + request.form["name"])
            return redirect(url_for("detail", wid=wid))
        except (ValueError, requests.RequestException) as e:
            flash(str(e))
    return render_template("form.html", w=get_whisky(wid), dists=d, casks=c, flavours=f)


# delete a whisky and everything it states
@app.route("/delete/<wid>", methods=["POST"])
def delete(wid):
    update(f"DELETE WHERE {{ wh:{safe_id(wid)} ?p ?o }}")
    flash("Deleted " + wid)
    return redirect(url_for("index"))


if __name__ == "__main__":
    app.run(debug=True)