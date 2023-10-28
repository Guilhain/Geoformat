```mermaid
%%{init: {'theme':''}}%%
flowchart LR
    style Geolayer fill:#FFFFFF,stroke:#000000;
    style Feature fill:#D8D5CE,stroke:#000000;
    
    A[Geolayer]
    B[metadata]
    C[features]
    MA(name)
    MB[fields]
    MBA[name]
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