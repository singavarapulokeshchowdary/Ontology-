#!/usr/bin/env python3
"""
build_kg.py - Stage 2 data ingestion for the Scottish Whisky Ontology.

Author    : Singavarapu Lokesh
Student ID: 2616963
Module    : CMM304 Knowledge Modelling and Reasoning (RGU, 2026-27)
Repo      : https://github.com/singavarapulokeshchowdary/Ontology-

Reads data/distilleries.csv and data/whiskies.csv, validates every value
against the ontology (regions, casks, flavours, peat levels), and writes:
  whisky-data.ttl : individuals only (ABox)
  whisky-kg.ttl   : ontology + individuals (load this into Protege / Fuseki)

Usage:  pip install rdflib   then   python build_kg.py
"""
import csv
import re
import sys
from datetime import date
from decimal import Decimal
from pathlib import Path

from rdflib import Graph, Literal, Namespace, URIRef
from rdflib.collection import Collection
from rdflib.namespace import DCTERMS, OWL, RDF, RDFS, XSD
from rdflib.term import BNode

HERE = Path(__file__).parent
ONTOLOGY = HERE / "whisky-ontology.ttl"
DISTILLERIES = HERE / "data" / "distilleries.csv"
WHISKIES = HERE / "data" / "whiskies.csv"
OUT_DATA = HERE / "whisky-data.ttl"
OUT_KG = HERE / "whisky-kg.ttl"

WH = Namespace("https://github.com/singavarapulokeshchowdary/Ontology-/whisky#")
PEAT_LEVELS = {"Unpeated", "Light", "Medium", "Heavy"}


def read_csv(path):
    with open(path, newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def valid_individuals(onto, cls):
    return {str(s).split("#")[-1] for s in onto.subjects(RDF.type, cls)}


def main():
    onto = Graph()
    onto.parse(ONTOLOGY, format="turtle")
    regions = valid_individuals(onto, WH.Region)
    casks = {str(s).split("#")[-1] for s in onto.subjects(RDF.type, WH.CaskType)}
    # cask individuals may now be typed by a CaskType subclass
    for sub in onto.subjects(RDFS.subClassOf, WH.CaskType):
        casks |= valid_individuals(onto, sub)
    flavours = valid_individuals(onto, WH.FlavourProfile)

    g = Graph()
    errors = []

    # ---- distilleries -------------------------------------------------
    dist_iris = []
    for row in read_csv(DISTILLERIES):
        if row["region"] not in regions:
            errors.append(f"Unknown region '{row['region']}' for {row['id']}")
            continue
        d = WH[row["id"]]
        dist_iris.append(d)
        g.add((d, RDF.type, OWL.NamedIndividual))
        g.add((d, RDF.type, WH.Distillery))
        g.add((d, RDFS.label, Literal(row["name"], lang="en")))
        g.add((d, WH.distilleryName, Literal(row["name"])))
        g.add((d, WH.foundedYear, Literal(int(row["foundedYear"]))))
        g.add((d, WH.locatedIn, WH[row["region"]]))
        g.add((d, DCTERMS.source, Literal(row["source"])))

    # ---- whiskies -----------------------------------------------------
    dist_ids = {str(d).split("#")[-1] for d in dist_iris}
    whisky_iris = []
    for row in read_csv(WHISKIES):
        wid = row["id"]
        if row["distillery"] not in dist_ids:
            errors.append(f"{wid}: unknown distillery '{row['distillery']}'")
            continue
        if row["peatLevel"] not in PEAT_LEVELS:
            errors.append(f"{wid}: bad peatLevel '{row['peatLevel']}'")
            continue
        if row["type"] not in {"SingleMalt", "BlendedWhisky", "GrainWhisky"}:
            errors.append(f"{wid}: bad type '{row['type']}'")
            continue
        w = WH[wid]
        whisky_iris.append(w)
        g.add((w, RDF.type, OWL.NamedIndividual))
        g.add((w, RDF.type, WH[row["type"]]))
        g.add((w, RDFS.label, Literal(row["name"], lang="en")))
        g.add((w, WH.whiskyName, Literal(row["name"])))
        if row["ageYears"].strip():          # NAS whiskies have no age statement
            g.add((w, WH.ageYears, Literal(int(row["ageYears"]))))
        g.add((w, WH.abv, Literal(Decimal(row["abv"]))))
        g.add((w, WH.peatLevel, Literal(row["peatLevel"])))
        g.add((w, WH.producedBy, WH[row["distillery"]]))
        for c in filter(None, row["casks"].split(";")):
            if c not in casks:
                errors.append(f"{wid}: unknown cask '{c}'")
            else:
                g.add((w, WH.maturedIn, WH[c]))
        for fl in filter(None, row["flavours"].split(";")):
            if fl not in flavours:
                errors.append(f"{wid}: unknown flavour '{fl}'")
            else:
                g.add((w, WH.hasFlavour, WH[fl]))
        g.add((w, DCTERMS.source, Literal(row["source"])))

    if errors:
        print("DATA ERRORS:")
        for e in errors:
            print("  -", e)
        sys.exit(1)

    # ---- owl:AllDifferent so cardinality axioms can be checked --------
    for members in (dist_iris, whisky_iris):
        node = BNode()
        lst = BNode()
        g.add((node, RDF.type, OWL.AllDifferent))
        g.add((node, OWL.distinctMembers, lst))
        Collection(g, lst, members)

    # ---- bind prefixes --------------------------------------------------
    for target in (g, onto):
        target.bind("wh", WH)
        target.bind("dcterms", DCTERMS)
        target.bind("owl", OWL)

    # ---- write ABox-only file (own ontology header) -------------------
    data = Graph()
    for p, n in g.namespaces():
        data.bind(p, n)
    for t in g:
        data.add(t)
    hdr = URIRef("https://github.com/singavarapulokeshchowdary/Ontology-/whisky-data")
    data.add((hdr, RDF.type, OWL.Ontology))
    data.add((hdr, OWL.imports, URIRef("https://github.com/singavarapulokeshchowdary/Ontology-/whisky")))
    data.add((hdr, DCTERMS.title, Literal("Scottish Whisky Knowledge Graph (individuals)", lang="en")))
    data.add((hdr, DCTERMS.creator, Literal("Singavarapu Lokesh")))
    data.add((hdr, RDFS.comment, Literal("Student ID 2616963, CMM304 Knowledge Modelling and Reasoning, RGU 2026-27", lang="en")))
    data.add((hdr, DCTERMS.created, Literal(date.today().isoformat(), datatype=XSD.date)))
    data.serialize(OUT_DATA, format="turtle")

    # ---- write merged KG (ontology + individuals) ---------------------
    merged = Graph()
    for p, n in onto.namespaces():
        merged.bind(p, n)
    for t in onto:
        merged.add(t)
    for t in g:
        merged.add(t)
    merged.serialize(OUT_KG, format="turtle")

    print(f"Distilleries: {len(dist_iris)}   Whiskies: {len(whisky_iris)}")
    print(f"Wrote {OUT_DATA.name} ({len(data)} triples) and {OUT_KG.name} ({len(merged)} triples)")


if __name__ == "__main__":
    main()
