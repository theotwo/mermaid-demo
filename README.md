# Mermaid Demo: Dog Food Subscriptions

An illustrative sample app used to demo Mermaid.

## How a new subscription works

```mermaid
flowchart LR
    A[New customer visits site] --> B[Creates dog profile]
    B --> C[Breed, age, weight, activity]
    C --> D{Health or allergy needs?}
    D -- Yes --> E[Adjust recipe]
    D -- No --> F[Standard blend]
    E --> G[Personalised recipe and portion]
    F --> G
    G --> H[Subscription created]
    H --> I[First box shipped]
    I --> J [Next box scheduled]
```
