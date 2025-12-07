# Example Lab Architecture Diagrams

This document provides example architectural diagrams for various Physical AI lab setups, illustrating the flow of data and interaction between components. These diagrams are designed using Mermaid syntax, which can be rendered directly within Docusaurus documentation.

## 1. On-Premise Lab Architecture

An on-premise lab keeps all resources local, ideal for low-latency and secure operations.

```mermaid
graph TD
    subgraph "On-Premise Lab"
        A[Physical Robot] --> B(Edge AI - Jetson)
        B --> C[Local Workstation/Server (RTX GPU)]
        C --> D(Local Storage)
        E[Internet] --- C
        C --- F(Local Network)
        F --- A
    end

    style A fill:#f9f,stroke:#333,stroke-width:2px
    style B fill:#bbf,stroke:#333,stroke-width:2px
    style C fill:#ccf,stroke:#333,stroke-width:2px
    style D fill:#ddf,stroke:#333,stroke-width:2px
    style F fill:#eef,stroke:#333,stroke-width:2px
```

**Description**:
*   **Physical Robot**: Interacts directly with the environment.
*   **Edge AI (Jetson)**: Performs real-time inference and control on the robot.
*   **Local Workstation/Server**: Hosts simulators, trains models, and manages data. Equipped with powerful RTX GPUs.
*   **Local Storage**: Stores datasets, models, and simulation results.
*   **Local Network**: High-speed connection for inter-component communication.

## 2. Cloud Lab Architecture

A cloud lab leverages external cloud providers for compute and storage, offering scalability and global access.

```mermaid
graph TD
    subgraph "Cloud Lab"
        A[Physical Robot] --> E[Internet]
        E --> B[Cloud GPU Instances (AWS g5/g6e)]
        B --> C(Cloud Storage)
        B --> D(Managed Cloud Services)
    end

    style A fill:#f9f,stroke:#333,stroke-width:2px
    style B fill:#bbf,stroke:#333,stroke-width:2px
    style C fill:#ccf,stroke:#333,stroke-width:2px
    style D fill:#ddf,stroke:#333,stroke-width:2px
```

**Description**:
*   **Physical Robot**: Connects to cloud resources via the internet. Latency is a key consideration.
*   **Cloud GPU Instances**: Provides elastic compute for training, large-scale simulation, and remote development.
*   **Cloud Storage**: Stores large datasets and models.
*   **Managed Cloud Services**: Used for various AI/ML tools, databases, and deployment.

## 3. Hybrid Lab Architecture

A hybrid approach combines the benefits of both on-premise and cloud resources.

```mermaid
graph TD
    subgraph "Hybrid Lab"
        A[Physical Robot] --> B(Edge AI - Jetson)
        B --> C[Local Workstation (RTX GPU)]
        C --> D(Local Storage)
        C --> E[Internet]
        E --> F[Cloud GPU Instances (AWS g5/g6e)]
        F --> G(Cloud Storage)
    end

    style A fill:#f9f,stroke:#333,stroke-width:2px
    style B fill:#bbf,stroke:#333,stroke-width:2px
    style C fill:#ccf,stroke:#333,stroke-width:2px
    style D fill:#ddf,stroke:#333,stroke-width:2px
    style F fill:#bbf,stroke:#333,stroke-width:2px
    style G fill:#ccf,stroke:#333,stroke-width:2px
```

**Description**:
*   **Physical Robot & Edge AI**: On-site for low-latency operations.
*   **Local Workstation**: Handles local development, small-scale training, and serves as a gateway to the cloud.
*   **Cloud GPU Instances/Storage**: Utilized for heavy model training, large-scale data processing, or burst computing needs.

## Adding Mermaid Diagrams to Docusaurus

To enable Mermaid diagram rendering in Docusaurus, you typically need to install and configure the `@docusaurus/remark-plugin-mermaid` plugin. Ensure your `docusaurus.config.ts` includes the necessary setup for Remark plugins.

```typescript
// docusaurus.config.ts example snippet
import remarkMermaid from 'remark-mermaid';

module.exports = {
  // ...
  markdown: {
    mermaid: true,
  },
  themes: ['@docusaurus/theme-mermaid'],
  presets: [
    [
      '@docusaurus/preset-classic',
      {
        docs: {
          remarkPlugins: [remarkMermaid],
          // ... other docs options
        },
        // ... other preset options
      },
    ],
  ],
  // ...
};
```
