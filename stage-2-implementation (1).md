# Stage 2: Implementation

## Ontology construction

The ontology (OWL 2 DL version 1.1.0) was created using Protégé with the namespace  `https://github.com/singavarapulokeshchowdary/Ontology-/whisky#`. It has 24 classes, 6 object properties and 8 data properties. The Dublin Core annotations (title, creator, dates, CC BY 4.0 licence, provenance) and the version IRI support FAIR publication (Appendix, Figures 2-1 to 2-4).

## Axioms and reasoning

Thirteen classes are named using equivalence axioms. Examples are PeatedWhisky (peatLevel value “Heavy”), AgedWhisky (ageYears of at least 12), SherryCaskedWhisky (maturedIn value Sherry), IslayMalt (existential restriction over producedBy and locatedIn) and MultiCaskWhisky (minimum qualified cardinality 2). Other constraints are cardinality, disjointness, functional, and inverse axioms. The graph was correctly classified by HermiT 1.4.3.456. The Macallan 18 Sherry Oak was inferred as AgedWhisky and SherryCaskedWhisky, and twelve whiskies as MultiCaskWhisky. Marking all individuals owl:AllDifferent is what lets the cardinality axioms be checked (Figures 2-5 to 2-9).

## External alignment

Whisky, Distillery and Region are subclasses of schema: Product, schema: Organisation and schema: Place, and FlavourProfile is a subclass of skos: Concept.

## Data ingestion

`build_kg.py`  uses rdflib to read two CSV files and check regions, casks, flavours and peat levels against the ontology. It writes the individuals and merged graph (20 distilleries, 24 whiskies, 968 triples), which I loaded into Fuseki (Figures 2-10 and 2-11).

## Appendix: Stage 2 screenshots

**Figure 2-1: Class hierarchy**

Protégé class hierarchy: CaskType, Distillery (schema:Organization), Region (schema:Place), Whisky (schema:Product) and FlavourProfile, with the defined classes under Whisky and Distillery.

<img src="stage-2/images/s2-01.png" width="559" alt="Figure 2-1: Class hierarchy">

<img src="stage-2/images/s2-02.png" width="536" alt="Figure 2-1: Class hierarchy">

**Figure 2-2: Object properties**

The four object properties producedBy, hasFlavour, locatedIn and maturedIn, each with its domain and range.

<img src="stage-2/images/s2-03.png" width="559" alt="Figure 2-2: Object properties">

<img src="stage-2/images/s2-04.png" width="559" alt="Figure 2-2: Object properties">

<img src="stage-2/images/s2-05.png" width="559" alt="Figure 2-2: Object properties">

<img src="stage-2/images/s2-06.png" width="559" alt="Figure 2-2: Object properties">

**Figure 2-3: Data properties**

The data properties abv, ageYears, foundedYear, peatLevel, distilleryName, whiskyName and wikidataEntity, with their domains and datatypes.

<img src="stage-2/images/s2-07.png" width="559" alt="Figure 2-3: Data properties">

<img src="stage-2/images/s2-08.png" width="559" alt="Figure 2-3: Data properties">

<img src="stage-2/images/s2-09.png" width="559" alt="Figure 2-3: Data properties">

<img src="stage-2/images/s2-10.png" width="559" alt="Figure 2-3: Data properties">

<img src="stage-2/images/s2-11.png" width="559" alt="Figure 2-3: Data properties">

<img src="stage-2/images/s2-12.png" width="559" alt="Figure 2-3: Data properties">

<img src="stage-2/images/s2-13.png" width="559" alt="Figure 2-3: Data properties">

**Figure 2-4: Ontology metadata**

Active ontology tab showing the ontology IRI, version and the Dublin Core annotations.

<img src="stage-2/images/s2-14.png" width="559" alt="Figure 2-4: Ontology metadata">

<img src="stage-2/images/s2-15.png" width="559" alt="Figure 2-4: Ontology metadata">

<img src="stage-2/images/s2-16.png" width="559" alt="Figure 2-4: Ontology metadata">

**Figure 2-5: PeatedWhisky definition**

Equivalence axiom for PeatedWhisky: a whisky whose peatLevel is “Heavy”.

<img src="stage-2/images/s2-17.png" width="559" alt="Figure 2-5: PeatedWhisky definition">

**Figure 2-6: AgedWhisky definition**

Equivalence axiom for AgedWhisky: a whisky with an ageYears value of 12 or more.

<img src="stage-2/images/s2-18.png" width="559" alt="Figure 2-6: AgedWhisky definition">

**Figure 2-7: SherryCaskedWhisky definition**

Equivalence axiom for SherryCaskedWhisky: a whisky matured in the Sherry cask.

<img src="stage-2/images/s2-19.png" width="559" alt="Figure 2-7: SherryCaskedWhisky definition">

**Figure 2-8: HermiT reasoner running**

HermiT 1.4.3.456 selected and active, with the inferred direct instances of MultiCaskWhisky listed.

<img src="stage-2/images/s2-20.png" width="559" alt="Figure 2-8: HermiT reasoner running">

**Figure 2-9: Inferred types**

The Macallan 18 Sherry Oak is asserted as a SingleMalt, and HermiT infers AgedWhisky and SherryCaskedWhisky (shown in yellow).

<img src="stage-2/images/s2-21.png" width="559" alt="Figure 2-9: Inferred types">

**Figure 2-10: Build script output**

Terminal output of build_kg.py: 20 distilleries, 24 whiskies, and the triple counts of the two files written.

<img src="stage-2/images/s2-22.png" width="559" alt="Figure 2-10: Build script output">

**Figure 2-11: Data loaded in Fuseki**

Fuseki query counting the triples in the whisky dataset.

<img src="stage-2/images/s2-23.png" width="559" alt="Figure 2-11: Data loaded in Fuseki">
