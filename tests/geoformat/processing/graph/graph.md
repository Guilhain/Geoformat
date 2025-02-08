# empty_graph_dict

```mermaid
graph TD;
```

# one_node_graph_dict

```mermaid
graph TD;
    A;
```

# sample_grah_dict

```mermaid
graph LR
    A ---|1| B
    B ---|2| C
    B ---|5| D
    C ---|1| D
    A ---|4| C
```

# negative_weight_graph_dict

```mermaid
graph TD;
    A -->|-1| B;
    A -->|4| C;
    B -->|-1| A;
    B -->|2| C;
    B -->|5| D;
    C -->|4| A;
    C -->|2| B;
    C -->|1| D;
    D -->|5| B;
    D -->|1| C;

```

# circle_graph_dict

```mermaid
graph TD;
    A -->|1| B;
    B -->|1| C;
    C -->|1| A;
```

# disconnected_nodes_graph_dict

```mermaid
graph TD;
    A -->|1| B;
    B -->|1| C;
    C;
    D;
```

# zero_weight_graph_dict

```mermaid
graph LR;
    A -->|0| B;
    A -->|4| C;
    B -->|0| A;
    B -->|2| C;
    B -->|5| D;
    C -->|4| A;
    C -->|2| B;
    C -->|1| D;
    D -->|5| B;
    D -->|1| C;
```

# complete_graph_dict

```mermaid
graph LR;
    A -->|1| B;
    A -->|2| C;
    A -->|3| D;
    B -->|1| A;
    B -->|4| C;
    B -->|5| D;
    C -->|2| A;
    C -->|4| B;
    C -->|6| D;
    D -->|3| A;
    D -->|5| B;
    D -->|6| C;
```

# no_edge_graph_dict

```mermaid
graph TD;
    A;
    B;
    C;
    D;
```

# bidirectional_graph_dict

```mermaid
graph LR;
    A -->|1| B;
    A -->|4| C;
    B -->|1| A;
    B -->|2| C;
    B -->|5| D;
    C -->|4| A;
    C -->|2| B;
    C -->|1| D;
    D -->|5| B;
    D -->|1| C;

```