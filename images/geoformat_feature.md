```mermaid
%%{
  init: {
    'theme': 'base',
    'themeVariables': {
      'fontFamily': 'CommitMono',
      'fontSize': '13',
      'primaryColor': '#ffffff',
      'primaryTextColor': '#000',
      'primaryBorderColor': '#525252',
      'clusterBorder': '#252525',
      'nodeBorder': '#737373'
    }
  }
}%%

flowchart LR
    classDef keyStyle fill:transparent, stroke:transparent
    classDef typStyle fill:transparent, stroke:transparent
    classDef wipStyle fill:transparent, stroke-dasharray: 5

    D[Feature]
    DA(Attributes)
    DB(Geometry)
    DAA["<i>field_name</i> [str]"]:::keyStyle
    DBA(type)
    DBB(coordinates)
    
    DAAT("[Union[all]]"):::typStyle
    DBAT("[str]"):::typStyle
    DBBT("List[Union[float]]"):::typStyle

    D --- DA
    D --- DB
    
        
    DA --- DAA
    DAA -.- DAAT

    DB --- DBA
    DB --- DBB
    
    DBA -.- DBAT
    DBB -.- DBBT


```