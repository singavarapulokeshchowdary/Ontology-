# Stage 1: Specification

## 1. Modelling and knowledge acquisition strategy

I used a middle-out approach because Scotch whisky is a small, well-documented domain. I started with real-world concepts: whiskies, distilleries, regions, casks and flavours. It didn't rely on abstract classes with no data as is common in a top-down design, nor did it have a list of spreadsheet columns as is common in a bottom-up design. Middle-out was used to arrive at core concepts based on the data, then it was followed by adding general terms and reasoning rules.

I followed three steps. I had gathered two tables from distillery sites and Wikipedia detailing 20 distilleries in 6 regions and 24 whiskies and their age, ABV, peat, casks and flavours. The initial concepts were repeated values and column headings.

Second, I generalised these concepts: Whisky became a subclass of schema:Product, Distillery of schema:Organization, Region of schema:Place and FlavourProfile of skos:Concept.

Third, I added subclasses such as SingleMalt, BlendedWhisky and GrainWhisky, and defined the cask type category as fortified-wine, spirit and wine casks. Automated reasoning was now seen as repeated patterns, defined classes.

The individual categories are Region, CaskType and FlavourProfile and peatLevel is just a value. Each record includes a dcterms:source note. The four whiskies without age statements have no ageYears value, so AgedWhisky uses an existential restriction.

## 2. Ontology Requirements Specification

**Purpose.** To let users search and automatically classify Scotch whiskies by origin, maturation, age, strength and flavour.

**Scope.** Whiskies, Distillers, Regions, Cask types, Flavour profiles and their connections. I have not included prices, ratings, bottlers, blend ingredients, vintages or production methods and non-Scottish whisky.

**Target users.** Whisky lovers and retailers selecting bottles, students of knowledge modelling, developers creating apps that work on the graph. All of them must be told why it is a peated or an aged bottle, and these are expressed as axioms in the ontology, not implicit in application code.

**Priorities.** Classification and retrieval questions (CQ1 to CQ5 and CQ9) matter most. Secondly, join, aggregation and schema questions (CQ6–CQ8 and CQ10–CQ14) are answered. Care must be taken with negation questions (CQ7 and CQ8) since OWL reasoning is open-world while the Stage 3 SPARQL are closed-world.

**Competency questions.** The following 14 questions address retrieval, filtering, negation, joins, aggregation, classification of one whisky, and questions about the schema itself. Most follow the templates “Which \[Class\] have \[property\] \[value\]?” and “How many \[Class\] are \[DefinedClass\]?”.

| ID   | Competency question                                                        | Archetype               |
|------|----------------------------------------------------------------------------|-------------------------|
| CQ1  | Which whiskies are peated, and what is their ABV?                          | Retrieval               |
| CQ2  | Which Islay single malts are aged 12 years or more?                        | Filtering               |
| CQ3  | Which whiskies are matured in a Sherry cask or in more than one cask type? | Disjunction             |
| CQ4  | How many whiskies belong to each defined class?                            | Aggregation             |
| CQ5  | Which peated whiskies have an ABV of 46.0 or more?                         | Conjunction             |
| CQ6  | Which distilleries are in Islay, and when were they founded?               | Retrieval               |
| CQ7  | Which whiskies are smoky but not peated?                                   | Negation                |
| CQ8  | Which whiskies match none of the defined classes?                          | Negation, coverage      |
| CQ9  | Which classes does Lagavulin 16 belong to?                                 | Instance classification |
| CQ10 | Which distilleries produce both a peated and an aged whisky?               | Join                    |
| CQ11 | Which Sherry-casked whiskies come from Speyside?                           | Multi-hop               |
| CQ12 | Which Islay malts are also Sherry-casked?                                  | Multi-hop               |
| CQ13 | What is the average ABV of each defined class?                             | Aggregation             |
| CQ14 | Which classes are defined by equivalence axioms?                           | Schema                  |

## 3. Conceptual model and knowledge acquisition

The glossary and data dictionary below define the concepts, attributes, relations and individuals. The first diagram shows the taxonomy, relations and attributes. The second shows one whisky, Lagavulin 16, as individuals.

<img src="stage-1/images/s1-01.png" width="624" alt="Diagram 1">

Ontology diagram

<img src="stage-1/images/s1-02.png" width="624" alt="Diagram 2">

Instance example

### Glossary

| Term                      | Definition                                                                                                                 |
|---------------------------|----------------------------------------------------------------------------------------------------------------------------|
| Whisky                    | A bottled Scotch whisky product; subclasses SingleMalt, BlendedWhisky and GrainWhisky are mutually disjoint                |
| Distillery                | A site where whisky is distilled; located in exactly one Region                                                            |
| Region                    | A Scotch whisky producing region (Speyside, Islay, Highland, Lowland, Campbeltown, Islands)                                |
| CaskType                  | The kind of cask used for maturation (FortifiedWineCask, SpiritCask, WineCask); 8 individuals such as ExBourbon and Sherry |
| FlavourProfile            | A flavour descriptor: Smoky, Fruity, Spicy, Floral, Malty, Maritime                                                        |
| PeatedWhisky              | Defined class: peatLevel is “Heavy”                                                                                        |
| AgedWhisky                | Defined class: ageYears of 12 or more                                                                                      |
| SherryCaskedWhisky        | Defined class: matured in the Sherry cask                                                                                  |
| IslayMalt                 | Defined class: a single malt produced by a distillery located in Islay                                                     |
| MultiCaskWhisky           | Defined class: matured in two or more cask types                                                                           |
| SmokyWhisky               | Defined class: has the Smoky flavour                                                                                       |
| HighStrengthWhisky        | Defined class: ABV of 46.0 or more                                                                                         |
| Region distillery classes | Six defined classes, one per region, such as IslayDistillery                                                               |

### Data dictionary

| Element        | Kind            | Domain     | Range                          | Notes                                            |
|----------------|-----------------|------------|--------------------------------|--------------------------------------------------|
| producedBy     | Object property | Whisky     | Distillery                     | Exactly 1; inverse produces                      |
| locatedIn      | Object property | Distillery | Region                         | Exactly 1; inverse containsDistillery            |
| maturedIn      | Object property | Whisky     | CaskType                       | 0 or more                                        |
| hasFlavour     | Object property | Whisky     | FlavourProfile                 | 0 or more                                        |
| whiskyName     | Data property   | Whisky     | xsd:string                     | Functional; subproperty of schema:name           |
| ageYears       | Data property   | Whisky     | xsd:integer                    | Functional; absent for no-age-statement whiskies |
| abv            | Data property   | Whisky     | xsd:decimal                    | Functional; percentage                           |
| peatLevel      | Data property   | Whisky     | Unpeated, Light, Medium, Heavy | Functional; enumerated                           |
| distilleryName | Data property   | Distillery | xsd:string                     | Functional; subproperty of schema:name           |
| foundedYear    | Data property   | Distillery | xsd:integer                    | Functional                                       |
| wikidataEntity | Data property   | Distillery | xsd:anyURI                     | Reserved for SPARQL federation                   |

## 4. Design patterns and reuse

I reused three design patterns: defined classes with necessary and sufficient conditions for automatic classification (e.g., PeatedWhisky), a value-partition style list using owl:oneOf to restrict peatLevel to four values, and controlled individuals for regions, casks and flavours.

I reused Schema.org terms for Product, Organization, Place and name, and SKOS for FlavourProfile. Since whisky concepts are more narrow, I didn't use strict equivalences, but rather subclass and subproperty links. I avoided importing a dedicated whisky ontology to keep the model self-contained. The wikidataEntity property links distilleries to Wikidata for Stage 4.
