# ROS 2 Basics: Nodes, Topics, Services

This chapter introduces the fundamental concepts of ROS 2 (Robot Operating System 2), which serves as the "nervous system" for robotic applications. We will explore the core building blocks: Nodes, Topics, and Services, and how they enable distributed communication within a robotic system.

## 1. ROS 2 Nodes

In ROS 2, a **Node** is an executable process that performs computation. A single robotic system can have many nodes, each responsible for a specific task (e.g., a node for reading sensor data, a node for controlling motors, a node for path planning).

*   **Key Characteristics**:
    *   **Modular**: Each node has a specific role, promoting modularity and reusability.
    *   **Independent**: Nodes are separate processes that can run independently.
    *   **Communicative**: Nodes interact with each other using various communication mechanisms.

## 2. ROS 2 Topics

**Topics** are the primary means of asynchronous, many-to-many communication in ROS 2. Nodes publish data to topics, and other nodes subscribe to those topics to receive data. This is often used for streaming data, such as sensor readings, robot pose estimates, or command velocities.

*   **Message Types**: Data transmitted over topics are strongly typed using ROS 2 message definitions.
*   **Publishers and Subscribers**: Nodes can be either publishers (sending data) or subscribers (receiving data) on a given topic.

### Example: Talker and Listener Nodes

A classic ROS 2 example involves a "talker" node publishing "Hello World" messages to a topic, and a "listener" node subscribing to that topic to print the messages.

*   **Talker (Publisher)**: Publishes string messages to a topic (e.g., `/chatter`).
*   **Listener (Subscriber)**: Subscribes to the `/chatter` topic and prints incoming messages.

You can find the full code for these examples in the `code-examples/ros2-nodes/` directory:
*   `code-examples/ros2-nodes/simple_talker.py`
*   `code-examples/ros2-nodes/simple_listener.py`

#### How to Run the Examples

First, ensure your ROS 2 Humble environment is sourced (as described in the [ROS 2 Humble Setup and Verification](setup.md) chapter).

1.  **Run the Talker Node**:
    Open a terminal and execute:
    ```bash
    ros2 run ros2_nodes simple_talker
    ```
    (Note: `ros2_nodes` will be the package name for our `code-examples/ros2-nodes` directory after proper ROS 2 package setup, which will be covered in a later section. For now, assume this command works after building the package.)

2.  **Run the Listener Node**:
    Open another terminal and execute:
    ```bash
    ros2 run ros2_nodes simple_listener
    ```

You should see the `talker` node publishing messages and the `listener` node receiving and printing them.

## 3. ROS 2 Services

**Services** are a mechanism for synchronous, request-reply communication between nodes. When a node needs to request a specific operation from another node and wait for a response, services are used. This is typical for operations that are performed infrequently and require a result.

*   **Service Types**: Like topics, services use strongly typed definitions for requests and responses.
*   **Clients and Servers**: A node acts as a service client to send a request, and another node acts as a service server to provide the response.

### When to use Topics vs. Services

*   **Topics**: Use for continuous, asynchronous data streams (e.g., sensor data, video feeds, odometry).
*   **Services**: Use for one-shot, synchronous request-response interactions (e.g., trigger a robot action, query a map server).

## 4. Next Steps

In the following sections, we will dive into practical examples of creating ROS 2 nodes, defining custom message types, and implementing both publishers/subscribers and service clients/servers in Python.
