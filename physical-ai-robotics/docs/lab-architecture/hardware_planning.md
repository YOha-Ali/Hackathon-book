# Hardware Planning & Budgeting

Effective hardware planning and budgeting are crucial for establishing a functional and sustainable Physical AI and robotics lab. This chapter guides you through the process of selecting appropriate hardware components, considering budget constraints, and making informed decisions about the trade-offs between various options.

## 1. Core Hardware Components for a Physical AI Lab

A typical Physical AI lab requires several key categories of hardware:

*   **Robots/Actuators**: The physical agents themselves (e.g., humanoid robots, robotic arms, mobile platforms). This is often the most significant investment.
*   **Sensors**: Devices to perceive the environment (e.g., cameras, LiDAR, depth sensors, IMUs, force/torque sensors).
*   **Edge AI Devices**: On-robot or near-robot compute for real-time AI inference (e.g., NVIDIA Jetson modules).
*   **Workstations/Servers**: For development, simulation, data processing, and AI model training (typically high-performance GPUs).
*   **Networking Equipment**: High-speed network for data transfer, especially between robots and compute.
*   **Peripherals**: Power supplies, charging stations, safety equipment, tools.

## 2. Budget-Based Lab Decisions

Your budget will significantly influence your hardware choices.

### 2.1 Low-Budget (Entry-Level) Lab:

*   **Robots**: Focus on smaller, simpler mobile platforms (e.g., TurtleBot 4), or low-cost robotic arms (e.g., myCobot).
*   **Sensors**: Basic RGB-D cameras (e.g., Intel RealSense) and IMUs.
*   **Edge AI**: NVIDIA Jetson Orin Nano.
*   **Workstation**: A single mid-range gaming PC with an NVIDIA RTX 3060/3070.
*   **Strategy**: Prioritize learning core concepts with minimal investment.

### 2.2 Mid-Budget (Advanced Development) Lab:

*   **Robots**: Mini humanoid platforms (e.g., Unitree Go2), more capable arms (e.g., Franka Emika Panda).
*   **Sensors**: High-resolution cameras, more accurate LiDAR, specialized sensors.
*   **Edge AI**: NVIDIA Jetson Orin NX.
*   **Workstation**: High-end PC with an NVIDIA RTX 4080/4090 or a small server with multiple GPUs.
*   **Strategy**: Balance performance with cost, enabling more complex research and development.

### 2.3 High-Budget (Research/Industrial) Lab:

*   **Robots**: Full-sized humanoid robots, industrial-grade robotic arms.
*   **Sensors**: Research-grade LiDAR, advanced vision systems, haptic sensors.
*   **Edge AI**: Multiple NVIDIA Jetson Orin AGX modules.
*   **Workstation/Server**: Dedicated GPU servers with multiple NVIDIA A100/H100 GPUs or cloud instances.
*   **Strategy**: Maximize performance and capabilities for cutting-edge research and industrial applications.

## 3. Edge vs. Cloud Trade-off Analysis

The decision between processing data at the edge (on-device) or in the cloud is a critical hardware planning consideration.

| Feature               | Edge Computing (e.g., Jetson)                                   | Cloud Computing (e.g., AWS g5/g6e)                                   |
| :-------------------- | :-------------------------------------------------------------- | :------------------------------------------------------------------- |
| **Latency**           | Very Low (real-time response)                                   | Higher (network round trip time)                                     |
| **Bandwidth**         | Low usage (only results transmitted)                            | High usage (raw data often transmitted)                              |
| **Privacy/Security**  | High (data processed locally)                                   | Moderate (data leaves local control)                                 |
| **Connectivity**      | Operates offline                                                | Requires constant internet connection                                |
| **Cost Model**        | High upfront (hardware), low operational (power)                | Low upfront, high operational (pay-per-use, data transfer)           |
| **Scalability**       | Limited by device capacity, scales by adding more devices       | Highly scalable on demand                                            |
| **Power Consumption** | Low (device-specific)                                           | High (data center, but shared)                                       |
| **Maintenance**       | Manual device maintenance                                       | Managed by cloud provider                                            |

## 4. Next Steps

With a clear understanding of lab architectures and hardware considerations, you can now begin to structure your physical AI system's core components, which will be covered in subsequent modules.
