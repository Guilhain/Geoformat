# Comment "découper" une géomtrie par une autre ?

## Définir les termes et concepts
Il convient de se mettre d'accord sur les termes que nous allons employer dans ce billet afin d'éviter les confusions.
On appelle ici "découpage" de géométries le fait de confronter deux géométries l'une par l'autre. Ainsi une géométrie
 (de référence) est découpée par une autre (que l'on appellera lame).
 
### les géométries
Le terme de géométrie ici renvoie aux sept géométries utilisées dans les SIG.
Pour résumer, nous y reviendrons dans un prochain billet, on les regroupe en 3 types :
* les basiques
    * *Point*: une paire de coordonnées
    * *Linestring*:  un ensemble de points liés les uns aux autres
    * *Polygon* : composé de *linestring*(s) qui commencent et se terminent sur les même coordonnées (il s'agit donc de 
    lignes fermées).
            * La première série de coordonnées correspond au contour du *Polygon*.
            * Si d'autres *linestring* sont présentent elles correspondent alors aux trous présents à l'intérieur de la 
            première *linestring*
* les composées
    * *MultiPoint*
    * *MultiLinestring*
    * *Polygon*
* un ensemble
    * *GeometryCollection* contient un ensemble de géométries simple ou composées


## paramètre en entrée

## resultat akttendus en sortie