# Stage 4: Web Application

## Aim and functions

The Flask app provides a browser page to the knowledge graph in Fuseki. They can only list and search whisky, open a whisky page, add, edit and delete a whisky.

## CRUD implementation

The app reads using SPARQL SELECT queries and writes using SPARQL Update over HTTP. **Read** has a list, a name search and a detail page. **Create** checks the type, peat level and ABV, makes the next WHISKYnn identifier and runs INSERT DATA. **Update** deletes the editable properties and inserts the new ones, so the old value is replaced. **Delete** removes every triple for that whisky with DELETE WHERE. I checked the change after each operation, using a Fuseki query. Inputs are escaped and identifiers checked to block SPARQL injection. The screenshots can be found in Appendix (Figures 4-1 to 4-10).

## Limitation

Fuseki has no reasoner, so a new whisky only gets its inferred classes after I reload the data into Protégé and run HermiT. It is still classified as the Stage 3 queries as it tests the definitions directly.

## Appendix: Stage 4 screenshots

**Figure 4-1: Whisky list (Read)**

Home page listing all 24 whiskies with age, ABV, peat level, distillery and region, read from Fuseki.

<img src="stage-4/images/s4-01.png" width="521" alt="Figure 4-1: Whisky list (Read)">

**Figure 4-2: Search (Read)**

Searching “ardbeg” returns only the two Ardbeg whiskies.

<img src="stage-4/images/s4-02.png" width="559" alt="Figure 4-2: Search (Read)">

**Figure 4-3: Detail page (Read)**

Detail page for Lagavulin 16 with its type, age, ABV, peat level, distillery, cask and flavours, plus Edit and Delete.

<img src="stage-4/images/s4-03.png" width="559" alt="Figure 4-3: Detail page (Read)">

**Figure 4-4: Add form (Create)**

Add form filled in for a test whisky: SingleMalt, age 12, ABV 40.0, Light, Glenfiddich, Sauternes cask, Malty and Smoky.

<img src="stage-4/images/s4-04.png" width="559" alt="Figure 4-4: Add form (Create)">

**Figure 4-5: After adding (Create)**

The app confirms “Added Test Whisky” and shows the new whisky with the values entered.

<img src="stage-4/images/s4-05.png" width="559" alt="Figure 4-5: After adding (Create)">

**Figure 4-6: New whisky in Fuseki (Create)**

Fuseki query showing the triples stored for the new whisky.

<img src="stage-4/images/s4-06.png" width="559" alt="Figure 4-6: New whisky in Fuseki (Create)">

**Figure 4-7: Edit and result (Update)**

Edit form with the ABV changed to 43.0, and the page after saving with the message “Updated Test Whisky”.

<img src="stage-4/images/s4-07.png" width="559" alt="Figure 4-7: Edit and result (Update)">

<img src="stage-4/images/s4-08.png" width="559" alt="Figure 4-7: Edit and result (Update)">

**Figure 4-8: Edited whisky in Fuseki (Update)**

The same Fuseki query now returns ABV 43.0, with a single abv triple, so the old value was replaced.

<img src="stage-4/images/s4-09.png" width="559" alt="Figure 4-8: Edited whisky in Fuseki (Update)">

**Figure 4-9: After deleting (Delete)**

The whisky list after Delete, with the deletion message and the test whisky no longer listed.

<img src="stage-4/images/s4-10.png" width="559" alt="Figure 4-9: After deleting (Delete)">

**Figure 4-10: Deleted whisky in Fuseki (Delete)**

The same Fuseki query returns no rows, so every triple of the whisky was removed.

<img src="stage-4/images/s4-11.png" width="559" alt="Figure 4-10: Deleted whisky in Fuseki (Delete)">
