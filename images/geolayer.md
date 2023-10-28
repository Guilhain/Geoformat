```mermaid
flowchart LR
    style subGeolayer fill:#FFFFFF,stroke:#000000;
    style subFeature fill:#D8D5CE,stroke:#000000;
    
    A[Geolayer]
    B>metadata]
    C>features]
    MA>name]
    MB>fields]
    MBA>name]
    MBAA>type]
    MBAB>width]
    MBAC>precision]
    MBAD>index]
    MC>geometry_ref]
    MD>constraints]
    ME>index]
    MF>matrix]
    MG>feature serialize]
    D[Feature]
    DA[Attributes]
    DB[Geometry]
    
    subgraph subGeolayer
        direction LR
        A --- B
        A --- C
        B --- MA
        B --- MB
        MB --- MBA
        MBA --- MBAA
        MBA --- MBAB
        MBA --- MBAC
        MBA --- MBAD
        B --- MC
        B --- MD
        B --- ME
        B --- MF
        B --- MG
        C --- D
        subgraph subFeature
            D --- DA
            D --- DB
        end
    end
```