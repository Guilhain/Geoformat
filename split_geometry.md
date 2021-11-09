# Comment "découper" une géométrie par une autre ?

## Définir les termes et concepts
Il convient de se mettre d'accord sur les termes que nous allons employer dans ce billet afin d'éviter les confusions.
On appelle ici "découpage" de géométries le fait de confronter deux géométries l'une avec l'autre. Ainsi une géométrie
 (de référence) est découpée par une autre (que l'on appellera lame).
 
### les géométries
Le terme de géométrie ici renvoie aux sept géométries utilisées dans les SIG.
Pour résumer, nous y reviendrons dans un prochain billet, on les regroupe en 3 types :
* __les types basiques__
    * *Point*: une paire de coordonnées
    * *Linestring*:  un ensemble de points liés les uns aux autres donc une chaine de segments.
    * *Polygon* : composé de *linestring*(s) qui commencent et se terminent sur les même coordonnées (il s'agit donc de 
    lignes fermées).
        * La première série de coordonnées correspond au contour du *Polygon*, pour être valide un polygon contient au 
        moins ça.
        * Si d'autres *linestring* sont présentes elles correspondent alors aux trous présents à l'intérieur de la 
        première *linestring*
* __les types composées__
    * *MultiPoint*: il s'agit de plusieurs *Point* réunis au sein d'une même géométrie.
    * *MultiLinestring* il s'agit de plusieurs *Linestring* réunis au sein d'une même géométrie.
    * *Polygon* il s'agit de plusieurs *Polygon* réunis au sein d'une même géométrie.
    On l'aura compris les géométries composées réunissent au sein d'une même géométrie plusieurs géométries basiques du
    même type.
* __un ensemble__
    * *GeometryCollection* contient un ensemble de géométries basiques ou composées qui peuvent être de types 
    différents.

C'est donc sur ces septs types de géométries que nous nous baserons pour répondre à la question auquel nous allons 
répondre ici.
Ces types de géométries seront donc les *input* et *output* attendus en entrée et sortie de l'outil que nous allons 
analyser.
Toutefois dans la rapide descriptions des géométries que nous venons de donner ici on se rend compte que l'information 
géométrique de base les composants se retrouve dans des notions plus simples : 
- *le point*
- *le segment*

Auquel nous pouvons ajouter la bbox : qui est le rectangle d'emprise ninimum à l'intérieur duquel se situe un point, 
un segment ou une géométrie.

### la precision / résolution et tolérance

On a généralement tendance à mettre sous le tapis deux notions qui pourtant sont essentiel à la pratique des SIG.
L'une est liée à un problème purement informatique, la virgule flotante, l'autre nous concerne plus en tant que
 cartographe c'est la résolution.


#### la précision / résolution
"la précision du périphérique en entrée (par exemple, une tablette à numériser) et l'échelle des documents en entrée"

#### la tolérance
Parlons informatique. Comment sont stockées nos coordonnées et à forciori comment sont stockées les réels (float) dans
 Python ? 

La tolérance correspond donc à une  valeur de distance. Deux objets distants l'un l'autre d'une longueur inférieure à 
cette valeur sont donc considérés comme confondus.

Attention une valeur de tolérance trop élevée peut avoir des effets indésirable. Deux objets distant de 2 mètres avec 
une tolèrance de 1 peuvent être considérés comme confondus. Puisque si on les déplace chacun de 1 mètre  l'un vers 
l'autre ils se confondent.

Pour conclure la précision et tolerance sont deux concepts qui vont de paire, l'un attrait au positionnement des géométries dans
l'espace qui est le leur l'autre permet d'admettre un seuil acceptable permettant aux géométries d'intéragir ensemble.

 
## paramètre en entrée

## resultat attendus en sortie


# Bibliographie
https://www.researchgate.net/profile/Sylvain_Pion
https://desktop.arcgis.com/fr/arcmap/10.3/manage-data/coverages/coverage-resolution-precision.htm
https://docs.python.org/3/tutorial/floatingpoint.html
Real Numbers and Robustness inComputational Geometry, Stefan Schirra - http://www.informatik.uni-trier.de/Reports/TR-08-2004/rnc6_03_schirra.pdf
