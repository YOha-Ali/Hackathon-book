# Humanoid Robot Models & URDF

To simulate and interact with robots, especially complex humanoid forms, we need a standardized way to describe their physical characteristics, joint structures, and sensor placements. The Unified Robot Description Format (URDF) is a key XML-based file format used in ROS 2 to achieve this.

## 1. Understanding URDF

**URDF** is an XML format for representing a robot model. It specifies the robot's kinematics (links and joints) and often includes visual and collision properties.

*   **Links**: Represent the rigid parts of the robot (e.g., torso, upper arm, hand).
*   **Joints**: Connect links and define their relative motion (e.g., revolute, prismatic, fixed).
*   **Visual Elements**: Describe the robot's appearance for rendering in simulators.
*   **Collision Elements**: Define the robot's physical boundaries for collision detection.
*   **Inertial Properties**: Describe the mass distribution for accurate physics simulation.

## 2. Xacro: XML Macros for URDF

Writing complex URDF files directly can be tedious and repetitive. **Xacro** (XML Macros) is an XML macro language that allows for more concise and readable robot descriptions. It enables you to use variables, mathematical expressions, and conditional statements to generate URDF.

## 3. Humanoid Robot Models

Humanoid robots, with their many degrees of freedom and complex anatomy, require detailed URDF/Xacro descriptions. Often, these models come with pre-defined descriptions from manufacturers or research institutions.

### Key Aspects of Humanoid URDFs:

*   **Many Joints**: Humanoids have numerous joints, often grouped for arms, legs, torso, and head.
*   **Sensor Integration**: Descriptions for cameras, IMUs (Inertial Measurement Units), force-torque sensors, and other onboard sensors.
*   **Complex Collisions**: Accurate collision models are crucial for realistic interaction with the environment.
*   **Actuator Limits**: Joint velocity, effort, and position limits are defined for each actuator.

## 4. Working with Robot Models in Simulators

Once a robot model is defined (e.g., as a URDF or SDF file), simulators like Gazebo and Isaac Sim can load and interpret it.

*   **Loading in Gazebo**: Gazebo uses SDF (Simulation Description Format), which is a superset of URDF. URDF models can often be converted to SDF or directly loaded.
*   **Loading in Isaac Sim**: Isaac Sim uses USD (Universal Scene Description) as its core format. URDF and SDF models are typically imported and converted into USD for use within Isaac Sim.

## 5. Next Steps

The next chapter will provide hands-on examples of loading and manipulating these robot models within Gazebo and Isaac Sim, and how to integrate them with ROS 2 for control.
