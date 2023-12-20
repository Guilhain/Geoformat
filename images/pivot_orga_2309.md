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

flowchart
    
    datageocore[Core Team]
    datageoupdate[Fast Data Team]
    pivot[(pivot)]
    infra[Infra Team]
    multinet[MultiNet R]

    
    subgraph Mappy / RSS 
        subgraph Datageo
            datageoupdate <--> datageocore
            datageoupdate -.-> pivot
        end
        PO <-->datageoupdate
        datageocore <--> infra 
        
        
    end
    subgraph TomTom
        multinet-->datageoupdate
    end

```