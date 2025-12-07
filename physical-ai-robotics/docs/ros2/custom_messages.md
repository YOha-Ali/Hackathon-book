# Creating Custom ROS 2 Messages

While ROS 2 provides a rich set of standard message types (`std_msgs`), in many robotic applications, you'll need to define your own custom message types to accurately represent the data being exchanged between nodes. This chapter guides you through creating custom ROS 2 messages, services, and actions.

## 1. Understanding ROS 2 Interface Definition Language (IDL)

ROS 2 uses an Interface Definition Language (IDL) to define custom message, service, and action types. These definitions are simple text files with `.msg`, `.srv`, or `.action` extensions.

*   **Messages (.msg)**: Describe the data structure for topics.
*   **Services (.srv)**: Describe the request and response structure for services.
*   **Actions (.action)**: Describe the goal, result, and feedback for actions.

## 2. Defining a Custom Message (.msg)

Let's define a simple custom message to represent a `RobotStatus`. This message might include the robot's name, its battery level, and a status message.

Create a file named `RobotStatus.msg` inside a `msg` directory within your ROS 2 package.

```
# RobotStatus.msg
string robot_name
float32 battery_level
string status_message
```

*   `string robot_name`: A string field for the robot's name.
*   `float32 battery_level`: A 32-bit floating-point number for battery level.
*   `string status_message`: A string field for a general status message.

## 3. Defining a Custom Service (.srv)

A service definition consists of a request part and a response part, separated by `---`. Let's create a service `GetRobotStatus` that requests no data but returns a `RobotStatus` message.

Create a file named `GetRobotStatus.srv` inside a `srv` directory within your ROS 2 package.

```
# GetRobotStatus.srv
---
RobotStatus status
```

*   The request part is empty, indicating no data is needed to request the status.
*   The response part contains a `RobotStatus` message, which we defined previously.

## 4. Defining a Custom Action (.action)

Actions are similar to services but are designed for long-running tasks that can be preempted. An action definition consists of three parts: goal, result, and feedback, separated by `---`.

Let's create a simple `MoveRobot` action.

Create a file named `MoveRobot.action` inside an `action` directory within your ROS 2 package.

```
# MoveRobot.action
# Goal
float32 target_x
float32 target_y
---
# Result
bool success
string message
---
# Feedback
float32 current_x
float32 current_y
float32 distance_remaining
```

*   **Goal**: `target_x` and `target_y` define the desired target coordinates.
*   **Result**: `success` indicates if the action completed successfully, and `message` provides additional information.
*   **Feedback**: `current_x`, `current_y` and `distance_remaining` provide real-time updates on the robot's progress.

## 5. Integrating Custom Messages into a ROS 2 Package

After defining your custom interfaces, you need to integrate them into your ROS 2 package's `package.xml` and `CMakeLists.txt` files so that they can be built and used by your ROS 2 nodes.

### 5.1 `package.xml` changes

Add these build and exec dependencies:

```xml
<build_depend>rosidl_default_generators</build_depend>
<exec_depend>rosidl_default_runtime</exec_depend>
<member_of_group>rosidl_interface_packages</member_of_group>
```

### 5.2 `CMakeLists.txt` changes

In your `CMakeLists.txt`, typically within an `ament_package()` block, you'll need to use `find_package` and `rosidl_generate_interfaces` to generate the necessary code for your custom messages.

```cmake
find_package(rosidl_default_generators REQUIRED)

rosidl_generate_interfaces(${PROJECT_NAME}
  "msg/RobotStatus.msg"
  "srv/GetRobotStatus.srv"
  "action/MoveRobot.action"
  DEPENDENCIES std_msgs # Add dependencies if your custom messages use standard types
)
```

After these changes, your custom messages will be built when you compile your ROS 2 package with `colcon build`.
