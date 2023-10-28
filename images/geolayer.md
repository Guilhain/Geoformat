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
      'clusterBorder': '#252525'
    }
  }
}%%

flowchart LR
    style Geolayer fill:#FFFFFF
    style Feature fill:#f0f0f0
    style Field fill:#f0f0f0
    style Geometry fill:#d9d9d9
    classDef nameFill fill:#7BFF0032

    
    A[Geolayer]
    B[metadata]
    C[features]
    MA(name)
    MB[fields]
    MBA[name]:::nameFill
    MBAA(type)
    MBAB(width)
    MBAC(precision)
    MBAD(index)
    MC(geometry_ref)
    MD(constraints)
    ME(index)
    MF(matrix)
    MG(feature serialize)
    D(Feature)
    DA(Attributes)
    DB[Geometry]
    DBA(type)
    DBB(coordinates)
    

    subgraph Geolayer
        direction LR
        A --- B
        A --- C
        B --- MA
        B --- MB
        subgraph Field
            MB --- MBA
            MBA --- MBAA
            MBA --- MBAB
            MBA --- MBAC
            MBA --- MBAD
        end
        B --- MC
        B --- MD
        B --- ME
        B --- MF
        B --- MG
        C --- D
        subgraph Feature
            D --- DA
            D --- DB
            subgraph Geometry
                DB --- DBA
                DB --- DBB
            end

        end
    end
```