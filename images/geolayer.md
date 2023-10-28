```mermaid
flowchart LR
    style geolayer fill:#FFFFFF,stroke:#000000;
    style feature fill:#D8D5CE,stroke:#000000;

    subgraph geolayer
        direction LR
        A[Geolayer] --- B>metadata]
        A --- C>features]
        B --- MA>name]
        B --- MB>fields]
        MB --- MBA>name]
        MBA --- MBAA>type]
        MBA --- MBAB>width]
        MBA --- MBAC>precision]
        MBA --- MBAD>index]
        B --- MC>geometry_ref]
        B --- MD>constraints]
        B --- ME>index]
        B --- MF>matrix]
        B --- MG>feature serialize]
        C --- D[Feature]
        subgraph feature
            D --- DA[Attributes]
            D --- DB[Geometry]
        end
    end
```