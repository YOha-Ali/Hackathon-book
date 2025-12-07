# ROS 2 Humble Setup and Verification

This section guides you through the process of setting up ROS 2 Humble on your Ubuntu 22.04 LTS system. ROS 2 (Robot Operating System 2) provides libraries and tools to help you build robot applications. Humble Hawksbill is a Long Term Support (LTS) release, recommended for its stability and extended support.

## 1. System Requirements

*   **Operating System**: Ubuntu 22.04 LTS (recommended).
*   **Internet Connection**: Required for downloading dependencies and software packages.

## 2. Install ROS 2 Humble

Follow these steps to install the ROS 2 Humble "Desktop Full" package. This includes ROS 2, `ros1_bridge`, and all tutorials and demos.

```bash
# 2.1. Set up locale
sudo apt update && sudo apt install locales
sudo locale-gen en_US en_US.UTF-8
sudo update-locale LC_ALL=en_US.UTF-8 LANG=en_US.UTF-8
export LANG=en_US.UTF-8

# 2.2. Add ROS 2 repository
sudo apt install software-properties-common
sudo add-apt-repository universe

sudo apt update && sudo apt install curl
sudo curl -sSL https://raw.githubusercontent.com/ros/rosdistro/master/ros.key -o /usr/share/keyrings/ros-archive-keyring.gpg

echo "deb [arch=$(dpkg --print-architecture) signed-by=/usr/share/keyrings/ros-archive-keyring.gpg] http://packages.ros.org/ros2/ubuntu $(. /etc/os-release && echo $UBUNTU_CODENAME) main" | sudo tee /etc/apt/sources.list.d/ros2.list > /dev/null

sudo apt update
sudo apt upgrade
sudo apt install ros-humble-desktop-full

# 2.3. Environment setup
echo "source /opt/ros/humble/setup.bash" >> ~/.bashrc
source ~/.bashrc # Apply changes to current session
```

## 3. Install Development Tools

Install common development tools required for ROS 2.

```bash
sudo apt install -y build-essential cmake git python3-pip
pip install colcon-common-extensions
```

## 4. Verify Your ROS 2 Installation

After installation, verify that ROS 2 is correctly set up by running a simple demo.

```bash
# In a new terminal (or after sourcing ~/.bashrc)
# Source the ROS 2 setup file
source /opt/ros/humble/setup.bash

# Run the talker demo
ros2 run demo_nodes_cpp talker
```
In another terminal, run the listener demo:
```bash
# In a new terminal (or after sourcing ~/.bashrc)
# Source the ROS 2 setup file
source /opt/ros/humble/setup.bash

# Run the listener demo
ros2 run demo_nodes_py listener
```
You should see the `talker` publishing messages like "Hello World: 1", "Hello World: 2", and the `listener` receiving them. This confirms your ROS 2 Humble installation is functional.
