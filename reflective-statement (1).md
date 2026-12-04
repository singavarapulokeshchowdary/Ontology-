# Reflective Statement

## Tools and experience

I used Protégé with the HermiT reasoner to develop and classify the ontology, Apache Jena Fuseki with SPARQL to manage the knowledge graph, Python (rdflib, Flask and requests) to populate data and develop the web application, and GitHub for version control.

Working with Protégé helped me understand ontology axioms and class relationships. Seeing The Macallan 18 Sherry Oak automatically receive two inferred types demonstrated the importance of equivalence axioms and automated classification. A key challenge was that Fuseki lacks built-in reasoning, requiring SPARQL filters to represent some class definitions and understand asserted versus inferred knowledge.

Competency queries helped evaluate ontology quality. Two whiskies were found by Query I8 that were outside any of the defined classes, indicating gaps in the design of the ontology and the need for more complete definitions of classes. I used to know very little about SPARQL Update (CREATE, UPDATE and DELETE) until I developed the Flask application.

Overall, I improved my skills in ontology development, semantic querying, Python programming, debugging and knowledge graph management. I also learned that successful execution does not guarantee correct outputs.

For future projects, I will conduct quality checks earlier, test changes as they come, name my files appropriately, commit to GitHub on a regular basis and give enough time to my application to get tested and do final testing of requirements.

## AI audit log

**Key prompts and strategies.** I used AI tools for guidance and support throughout the coursework. I provided the project topic and assessment requirements and used AI assistance to understand the different stages of development, including ontology modelling, Python scripts, competency queries and web application development. Completed the tasks one by one; explained, suggested and troubleshooting if I faced difficulties. I also used AI assistance to understand error messages, improve code and queries, and simplify technical explanations.

**Errors found and corrected.**

1.  The edit routine was originally creating a SPARQL update that had the wrong closing braces. Fuseki rejected the request with a "400 Bad Request" error. I read the update statement, fixed up the formatting, and tried the operation once again. Then the edit function replaced the ABV value successfully.

2.  The first version of query I14 returned 26 rows instead of the expected 13 rows for the 13 defined classes. After checking the query results against the equivalence axioms in Protégé, I identified duplicate results. I corrected the query by adding DISTINCT, executed it again and replaced the earlier screenshot with the corrected output.

**Design choices.** My key design decisions were: select the topic, define the requirements that the reasoner should classify the whiskies as being peated, sherry-casked or aged, and use Fuseki to check competency queries and create, edit and delete operations. I used AI-generated suggestions as guidance but reviewed, tested and verified the outputs before including them in my implementation. The final decisions about the ontology requirements, testing and acceptance of results were based on my understanding of the coursework requirements and the results obtained during development.

## Acknowledgement

I acknowledge the use of AI tools for guidance and support during this assessment. AI assistance was used to generate ideas, understand technical concepts, develop and review code and SPARQL queries, troubleshoot errors and improve written explanations. The suggested outputs were reviewed and tested during implementation.
