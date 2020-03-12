# Comment "découper" une géométrie par une autre ?

## Définir les termes et concepts
Il convient de se mettre d'accord sur les termes que nous allons employer dans ce billet afin d'éviter les confusions.
On appelle ici "découpage" de géométries le fait de confronter deux géométries l'une par l'autre. Ainsi une géométrie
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
TODO : integretion la notion de point segment bbox qui sont les éléments constitufis des géométries (permet de faire le 
distingo entre l'input/ouput attendu et les géométries avec lesquelles on va réellement travailler)

OK
## paramètre en entrée

## resultat attendus en sortie