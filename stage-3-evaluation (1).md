# Stage 3: Evaluation

## Competency question verification

I converted all 14 competency questions into SPARQL queries and executed them in Apache Jena Fuseki using whisky-kg.ttl. All 14 queries returned the expected results, confirming that the knowledge graph supports the required competency questions. Since Fuseki does not provide a built-in reasoner, I represented the class definitions using SPARQL filters. The query results matched HermiT's classification in Protégé, demonstrating consistency between the two approaches (Appendix, Figures 3-1 to 3-14).

## Quality dimensions

**Coherency:**  HermiT confirmed that the ontology is logically consistent, with no identified contradictions.. **Coverage:** All of the competency questions have been answered. However, CQ8 identified two whiskies, Glenmorangie The Original 10 and Talisker 10, that were not covered by any defined classes. This shows that this is a gap in class coverage. **Validity:** The build script validates the data by rejecting unknown regions, casks, flavours and peat levels, helping prevent invalid entries. **Accuracy:** Data values were collected from distillery websites and Wikipedia. These sources are marked as "verify" in dcterms:source, where the most critical accuracy risk is in checking the value against the original source.

## Queries and results

### CQ1 (I1)

```sparql
PREFIX wh: <https://github.com/singavarapulokeshchowdary/Ontology-/whisky#>
SELECT ?name ?abv WHERE {
  ?w wh:whiskyName ?name ; wh:abv ?abv ; wh:peatLevel "Heavy" .
} ORDER BY DESC(?abv) ?name
```

### CQ2 (I2)

```sparql
PREFIX wh: <https://github.com/singavarapulokeshchowdary/Ontology-/whisky#>
SELECT ?name ?age WHERE {
  ?w a wh:SingleMalt ; wh:whiskyName ?name ; wh:ageYears ?age ;
     wh:producedBy/wh:locatedIn wh:Islay .
  FILTER(?age >= 12)
} ORDER BY DESC(?age)
```

### CQ3 (I3)

```sparql
PREFIX wh: <https://github.com/singavarapulokeshchowdary/Ontology-/whisky#>
SELECT DISTINCT ?name WHERE {
  ?w wh:whiskyName ?name ; wh:maturedIn wh:Sherry , ?other .
  FILTER(?other != wh:Sherry)
} ORDER BY ?name
```

### CQ4 (I4)

```sparql
PREFIX wh: <https://github.com/singavarapulokeshchowdary/Ontology-/whisky#>
SELECT ?class (COUNT(DISTINCT ?w) AS ?whiskies) WHERE {
  ?w wh:whiskyName ?n .
  { ?w wh:peatLevel "Heavy" BIND("PeatedWhisky" AS ?class) }
  UNION { ?w wh:ageYears ?a FILTER(?a >= 12) BIND("AgedWhisky" AS ?class) }
  UNION { ?w wh:maturedIn wh:Sherry BIND("SherryCaskedWhisky" AS ?class) }
  UNION { ?w a wh:SingleMalt ; wh:producedBy/wh:locatedIn wh:Islay BIND("IslayMalt" AS ?class) }
  UNION { ?w wh:maturedIn ?c1 , ?c2 FILTER(?c1 != ?c2) BIND("MultiCaskWhisky" AS ?class) }
  UNION { ?w wh:hasFlavour wh:Smoky BIND("SmokyWhisky" AS ?class) }
  UNION { ?w wh:abv ?hs FILTER(?hs >= 46.0) BIND("HighStrengthWhisky" AS ?class) }
} GROUP BY ?class ORDER BY DESC(?whiskies)
```

### CQ5 (I5)

```sparql
PREFIX wh: <https://github.com/singavarapulokeshchowdary/Ontology-/whisky#>
SELECT ?name ?abv WHERE {
  ?w wh:whiskyName ?name ; wh:abv ?abv ; wh:peatLevel "Heavy" .
  FILTER(?abv >= 46.0)
} ORDER BY DESC(?abv)
```

### CQ6 (I6)

```sparql
PREFIX wh: <https://github.com/singavarapulokeshchowdary/Ontology-/whisky#>
SELECT ?name ?year WHERE {
  ?d a wh:Distillery ; wh:distilleryName ?name ; wh:foundedYear ?year ; wh:locatedIn wh:Islay .
} ORDER BY ?year
```

### CQ7 (I7)

```sparql
PREFIX wh: <https://github.com/singavarapulokeshchowdary/Ontology-/whisky#>
SELECT ?name WHERE {
  ?w wh:whiskyName ?name ; wh:hasFlavour wh:Smoky ; wh:peatLevel ?peat .
  FILTER(?peat != "Heavy")
} ORDER BY ?name
```

### CQ8 (I8)

```sparql
PREFIX wh: <https://github.com/singavarapulokeshchowdary/Ontology-/whisky#>
SELECT ?name WHERE {
  ?w wh:whiskyName ?name ; wh:abv ?abv ; wh:peatLevel ?peat .
  OPTIONAL { ?w wh:ageYears ?age }
  FILTER(?peat != "Heavy")
  FILTER(!BOUND(?age) || ?age < 12)
  FILTER(?abv < 46.0)
  FILTER NOT EXISTS { ?w wh:maturedIn wh:Sherry }
  FILTER NOT EXISTS { ?w wh:hasFlavour wh:Smoky }
  FILTER NOT EXISTS { ?w wh:producedBy/wh:locatedIn wh:Islay }
  FILTER NOT EXISTS { ?w wh:maturedIn ?c1 , ?c2 . FILTER(?c1 != ?c2) }
} ORDER BY ?name
```

### CQ9 (I9)

```sparql
PREFIX wh: <https://github.com/singavarapulokeshchowdary/Ontology-/whisky#>
SELECT DISTINCT ?class WHERE {
  BIND(wh:WHISKY01 AS ?w)
  { ?w wh:peatLevel "Heavy" BIND("PeatedWhisky" AS ?class) }
  UNION { ?w wh:ageYears ?a FILTER(?a >= 12) BIND("AgedWhisky" AS ?class) }
  UNION { ?w wh:maturedIn wh:Sherry BIND("SherryCaskedWhisky" AS ?class) }
  UNION { ?w a wh:SingleMalt ; wh:producedBy/wh:locatedIn wh:Islay BIND("IslayMalt" AS ?class) }
  UNION { ?w wh:maturedIn ?c1 , ?c2 FILTER(?c1 != ?c2) BIND("MultiCaskWhisky" AS ?class) }
  UNION { ?w wh:hasFlavour wh:Smoky BIND("SmokyWhisky" AS ?class) }
  UNION { ?w wh:abv ?hs FILTER(?hs >= 46.0) BIND("HighStrengthWhisky" AS ?class) }
} ORDER BY ?class
```

### CQ10 (I10)

```sparql
PREFIX wh: <https://github.com/singavarapulokeshchowdary/Ontology-/whisky#>
SELECT DISTINCT ?distillery WHERE {
  ?d wh:distilleryName ?distillery .
  ?p wh:producedBy ?d ; wh:peatLevel "Heavy" .
  ?a wh:producedBy ?d ; wh:ageYears ?age .
  FILTER(?age >= 12)
} ORDER BY ?distillery
```

### CQ11 (I11)

```sparql
PREFIX wh: <https://github.com/singavarapulokeshchowdary/Ontology-/whisky#>
SELECT ?name ?distillery WHERE {
  ?w wh:whiskyName ?name ; wh:maturedIn wh:Sherry ; wh:producedBy ?d .
  ?d wh:distilleryName ?distillery ; wh:locatedIn wh:Speyside .
} ORDER BY ?distillery ?name
```

### CQ12 (I12)

```sparql
PREFIX wh: <https://github.com/singavarapulokeshchowdary/Ontology-/whisky#>
SELECT ?name WHERE {
  ?w a wh:SingleMalt ; wh:whiskyName ?name ; wh:maturedIn wh:Sherry ;
     wh:producedBy/wh:locatedIn wh:Islay .
} ORDER BY ?name
```

### CQ13 (I13)

```sparql
PREFIX wh: <https://github.com/singavarapulokeshchowdary/Ontology-/whisky#>
SELECT ?class (ROUND(AVG(?abv)*10)/10 AS ?avgAbv) WHERE {
  ?w wh:abv ?abv .
  { ?w wh:peatLevel "Heavy" BIND("PeatedWhisky" AS ?class) }
  UNION { ?w wh:ageYears ?age FILTER(?age >= 12) BIND("AgedWhisky" AS ?class) }
  UNION { ?w wh:maturedIn wh:Sherry BIND("SherryCaskedWhisky" AS ?class) }
  UNION { ?w wh:abv ?strong FILTER(?strong >= 46.0) BIND("HighStrengthWhisky" AS ?class) }
} GROUP BY ?class ORDER BY DESC(?avgAbv)
```

### CQ14 (I14)

```sparql
PREFIX wh: <https://github.com/singavarapulokeshchowdary/Ontology-/whisky#>
PREFIX owl: <http://www.w3.org/2002/07/owl#>
SELECT DISTINCT ?class WHERE {
  ?c owl:equivalentClass ?definition .
  FILTER(STRSTARTS(STR(?c), STR(wh:)))
  BIND(STRAFTER(STR(?c), "#") AS ?class)
} ORDER BY ?class
```

## Appendix: Stage 3 screenshots

**Figure 3-1: CQ1 (I1) Peated whiskies**

Five whiskies: Ardbeg Uigeadail (54.2), Ardbeg 10 (46.0), Caol Ila 12 and Lagavulin 16 (43.0), and Laphroaig 10 (40.0).

<img src="stage-3/images/s3-01.png" width="559" alt="Figure 3-1: CQ1 (I1) Peated whiskies">

**Figure 3-2: CQ2 (I2) Islay malts aged 12 or more**

Three results: Lagavulin 16 (16 years), Bowmore 12 and Caol Ila 12 (12 years).

<img src="stage-3/images/s3-02.png" width="559" alt="Figure 3-2: CQ2 (I2) Islay malts aged 12 or more">

**Figure 3-3: CQ3 (I3) Sherry-casked and multi-cask whiskies**

Twelve whiskies, from Aberlour 12 Double Cask to The Glenlivet 18, matured in Sherry and at least one other cask type.

<img src="stage-3/images/s3-03.png" width="559" alt="Figure 3-3: CQ3 (I3) Sherry-casked and multi-cask whiskies">

<img src="stage-3/images/s3-04.png" width="401" alt="Figure 3-3: CQ3 (I3) Sherry-casked and multi-cask whiskies">

**Figure 3-4: CQ4 (I4) Whiskies in each defined class**

Counts per class: AgedWhisky 15, SherryCaskedWhisky 14, MultiCaskWhisky 12, IslayMalt 7, SmokyWhisky 7, HighStrengthWhisky 5, PeatedWhisky 5.

<img src="stage-3/images/s3-05.png" width="559" alt="Figure 3-4: CQ4 (I4) Whiskies in each defined class">

**Figure 3-5: CQ5 (I5) High-strength peated whiskies**

Two results: Ardbeg Uigeadail (54.2) and Ardbeg 10 (46.0).

<img src="stage-3/images/s3-06.png" width="559" alt="Figure 3-5: CQ5 (I5) High-strength peated whiskies">

**Figure 3-6: CQ6 (I6) Islay distilleries**

Six distilleries ordered by founding year, from Bowmore (1779) to Bruichladdich (1881).

<img src="stage-3/images/s3-07.png" width="559" alt="Figure 3-6: CQ6 (I6) Islay distilleries">

**Figure 3-7: CQ7 (I7) Smoky but not peated whiskies**

Two results: Bowmore 12 and Highland Park 12.

<img src="stage-3/images/s3-08.png" width="559" alt="Figure 3-7: CQ7 (I7) Smoky but not peated whiskies">

**Figure 3-8: CQ8 (I8) Whiskies in no defined class**

Two whiskies match no defined class: Glenmorangie The Original 10 and Talisker 10.

<img src="stage-3/images/s3-09.png" width="559" alt="Figure 3-8: CQ8 (I8) Whiskies in no defined class">

**Figure 3-9: CQ9 (I9) Classes of Lagavulin 16**

Four classes: AgedWhisky, IslayMalt, PeatedWhisky and SmokyWhisky.

<img src="stage-3/images/s3-10.png" width="559" alt="Figure 3-9: CQ9 (I9) Classes of Lagavulin 16">

**Figure 3-10: CQ10 (I10) Distilleries with a peated and an aged whisky**

Two distilleries: Caol Ila and Lagavulin.

<img src="stage-3/images/s3-11.png" width="559" alt="Figure 3-10: CQ10 (I10) Distilleries with a peated and an aged whisky">

**Figure 3-11: CQ11 (I11) Sherry-casked Speyside whiskies**

Seven whiskies from Aberlour, Glenfiddich, The Balvenie, The Glenlivet and The Macallan.

<img src="stage-3/images/s3-12.png" width="559" alt="Figure 3-11: CQ11 (I11) Sherry-casked Speyside whiskies">

**Figure 3-12: CQ12 (I12) Islay malts that are Sherry-casked**

Two results: Ardbeg Uigeadail and Bowmore 12.

<img src="stage-3/images/s3-13.png" width="559" alt="Figure 3-12: CQ12 (I12) Islay malts that are Sherry-casked">

**Figure 3-13: CQ13 (I13) Average ABV per defined class**

HighStrengthWhisky 48.4, PeatedWhisky 45.2, SherryCaskedWhisky 42.5 and AgedWhisky 41.2.

<img src="stage-3/images/s3-14.png" width="559" alt="Figure 3-13: CQ13 (I13) Average ABV per defined class">

**Figure 3-14: CQ14 (I14) Classes defined by equivalence axioms**

The 13 classes with equivalence axioms in the ontology.

<img src="stage-3/images/s3-15.png" width="559" alt="Figure 3-14: CQ14 (I14) Classes defined by equivalence axioms">

<img src="stage-3/images/s3-16.png" width="559" alt="Figure 3-14: CQ14 (I14) Classes defined by equivalence axioms">

<img src="stage-3/images/s3-17.png" width="333" alt="Figure 3-14: CQ14 (I14) Classes defined by equivalence axioms">
