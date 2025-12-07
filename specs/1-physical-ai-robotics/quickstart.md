# Quickstart Guide: Physical AI & Humanoid Robotics Book

**Feature Branch**: `1-physical-ai-robotics`  
**Created**: 2025-12-06  
**Status**: Draft  
**Spec**: specs/1-physical-ai-robotics/spec.md
**Plan**: specs/1-physical-ai-robotics/plan.md

## Overview

This quickstart guide provides the essential steps to set up your development environment and run a foundational example from the "Physical AI & Humanoid Robotics" book. It aims to get you up and running quickly, demonstrating the core components of the documented physical AI systems.

## 1. System Requirements

*   **Operating System**: Ubuntu 22.04 LTS (recommended).
*   **Hardware**: A machine capable of running ROS 2 Humble and a basic Gazebo simulation. A dedicated GPU (NVIDIA RTX series recommended) will significantly enhance simulation performance.
*   **Disk Space**: At least 50 GB free disk space.
*   **Internet Connection**: Required for downloading dependencies and software packages.

## 2. Initial Setup

### 2.1 Install ROS 2 Humble

Follow the official ROS 2 Humble installation guide for Ubuntu 22.04.

```bash
# Example commands (refer to official docs for full instructions)
sudo apt update && sudo apt install locales
sudo locale-gen en_US en_US.UTF-8
sudo update-locale LC_ALL=en_US.UTF-8 LANG=en_US.UTF-8
export LANG=en_US.UTF-8

sudo apt install software-properties-common
sudo add-apt-repository universe

sudo apt update && sudo apt install curl
sudo curl -sSL https://raw.githubusercontent.com/ros/rosdistro/master/ros.key -o /usr/share/keyrings/ros-archive-keyring.gpg

echo "deb [arch=$(dpkg --print-architecture) signed-by=/usr/share/keyrings/ros-archive-keyring.gpg] http://packages.ros.org/ros2/ubuntu $(. /etc/os-release && echo $UBUNTU_CODENAME) main" | sudo tee /etc/apt/sources.list.d/ros2.list > /dev/null

sudo apt update
sudo apt upgrade

# Install ROS 2 Humble Desktop Full
sudo apt install ros-humble-desktop-full

# Environment setup
echo "source /opt/ros/humble/setup.bash" >> ~/.bashrc
source ~/.bashrc
```

### 2.2 Install Development Tools

```bash
sudo apt install -y build-essential cmake git python3-pip
pip install colcon-common-extensions
```

## 3. Clone the Book's Code Examples

Clone the accompanying code examples repository:

```bash
git clone https://github.com/your-org/physical-ai-robotics-code-examples.git
cd physical-ai-robotics-code-examples
```

## 4. Run a Basic ROS 2 Example

Navigate to a basic ROS 2 example and run it.

```bash
# Example: Running the ROS 2 Humble "talker-listener" demo
source /opt/ros/humble/setup.bash
source install/setup.bash # If you've built anything in your workspace

ros2 run demo_nodes_cpp talker
ros2 run demo_nodes_py listener
```

## 5. Next Steps

*   Refer to the `plan.md` for the full architecture and development roadmap.
*   Explore `specs/1-physical-ai-robotics/spec.md` for detailed feature requirements and success criteria.
*   Proceed to Module 1 of the book for in-depth guidance on ROS 2.
