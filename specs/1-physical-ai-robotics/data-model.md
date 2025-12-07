# Data Model: AI/Spec-Driven Book on Physical AI & Humanoid Robotics

**Feature Branch**: `1-physical-ai-robotics`  
**Created**: 2025-12-06  
**Status**: Draft  
**Spec**: specs/1-physical-ai-robotics/spec.md
**Plan**: specs/1-physical-ai-robotics/plan.md

## Key Entities for Documentation and Implementation

This document outlines the primary conceptual entities that will be documented and utilized within the hands-on examples of the Physical AI & Humanoid Robotics book. These entities represent core components or concepts within the physical AI systems discussed.

### 1. ROS 2 Nodes

*   **Description**: Fundamental units of computation in a ROS 2 graph. Each node performs a specific task (e.g., sensor driver, controller, algorithm).
*   **Attributes**:
    *   `name`: Unique identifier for the node instance.
    *   `type`: Functional classification (e.g., `publisher`, `subscriber`, `service_server`, `action_client`).
    *   `language`: Implementation language, primarily Python.
    *   `topics`: List of ROS topics published to or subscribed from.
    *   `services`: List of ROS services offered or consumed.
    *   `actions`: List of ROS actions offered or consumed.
*   **Relationships**: Interacts with other ROS 2 Nodes via topics, services, and actions.

### 2. Humanoid Robots (Simulated)

*   **Description**: Digital representations of humanoid robots used for simulation, testing, and algorithm development without physical hardware.
*   **Attributes**:
    *   `model_name`: Identifier for the robot model (e.g., `Unitree Go2`, `humanoid_v1`).
    *   `kinematics`: Description of joints, links, and degrees of freedom.
    *   `sensors`: List of simulated sensors (e.g., cameras, LIDAR, IMU, joint encoders).
    *   `actuators`: List of simulated actuators (e.g., joint motors).
    *   `urdf_description`: Link to URDF/SDF model file.
*   **Relationships**: Operates within Digital Twin Environments. Controlled by ROS 2 Nodes.

### 3. Digital Twin Environments

*   **Description**: Simulated 3D worlds where humanoid robots interact with their virtual surroundings.
*   **Attributes**:
    *   `platform`: Simulation platform (e.g., Gazebo, NVIDIA Isaac Sim, Unity).
    *   `environment_name`: Identifier for the specific simulated world (e.g., `office_scenario`, `warehouse_v1`).
    *   `assets`: List of static and dynamic objects within the environment.
    *   `physics_engine`: Underlying physics simulation engine.
*   **Relationships**: Hosts Humanoid Robots (Simulated). Provides sensor data to and receives commands from ROS 2 Nodes.

### 4. NVIDIA Jetson Devices

*   **Description**: Edge AI hardware platforms used for deploying and executing AI models directly on the robot or nearby.
*   **Attributes**:
    *   `model`: Specific Jetson model (e.g., `Orin Nano`, `Orin NX`).
    *   `compute_capacity`: GPU/CPU specifications.
    *   `deployed_models`: List of AI models running on the device.
    *   `interfaces`: Communication interfaces (e.g., CSI camera, Ethernet, USB).
*   **Relationships**: Hosts Perception and other Edge AI algorithms. Communicates with ROS 2 Nodes.

### 5. Large Language Models (LLMs)

*   **Description**: AI models used for natural language understanding and generation, primarily for cognitive robotic planning and high-level command interpretation.
*   **Attributes**:
    *   `model_name`: Identifier for the specific LLM (e.g., `GPT-4`, `Llama 2`).
    *   `api_endpoint`: (If API-based) API access point.
    *   `local_deployment_method`: (If open-source) Method for running locally.
    *   `input_format`: Expected input structure (e.g., text, JSON).
    *   `output_format`: Expected output structure (e.g., text, structured action plan).
*   **Relationships**: Receives input from OpenAI Whisper. Outputs plans/commands to ROS 2 Nodes for execution.

### 6. OpenAI Whisper

*   **Description**: Speech-to-text model used to transcribe spoken human commands into text for LLM processing.
*   **Attributes**:
    *   `model_size`: Size of the Whisper model (e.g., `tiny`, `base`, `small`, `medium`, `large`).
    *   `api_endpoint`: (If API-based) API access point.
    *   `local_deployment_method`: (If open-source) Method for running locally.
    *   `input_audio_format`: Expected audio input format.
    *   `output_text_format`: Output text format.
*   **Relationships**: Receives audio input. Provides text output to LLMs.

### 7. System Architectures

*   **Description**: High-level designs for setting up Physical AI development and deployment environments.
*   **Types**:
    *   `On-Prem Lab`: Fully local infrastructure, typically with powerful workstations.
    *   `Cloud Lab`: Cloud-based compute and storage, often for training and large-scale simulation.
    *   `Hybrid Lab`: Combination of on-prem and cloud resources.
*   **Attributes**:
    *   `resource_allocation`: CPU, GPU, memory, storage for each component.
    *   `network_topology`: How components communicate (local, VPN, cloud VPC).
    *   `cost_considerations`: Budget analysis for each type.
    *   `scalability_factors`: How each architecture scales with demand.
*   **Relationships**: Integrates various entities (Jetson, LLMs, Simulation environments).

### 8. Capstone Pipeline

*   **Description**: An end-to-end integrated workflow demonstrating an autonomous humanoid robot performing a task based on a voice command.
*   **Components**:
    *   `Voice Input`: Via OpenAI Whisper.
    *   `Cognitive Planning`: Via LLMs.
    *   `Perception`: Via NVIDIA Jetson and computer vision models.
    *   `Navigation`: Via ROS 2 Nav2 stack.
    *   `Manipulation`: Via ROS 2 control interfaces for robot arm/hand.
*   **Relationships**: Orchestrates the interaction and data flow between all other key entities.