import sys
import subprocess
import time

def main():
    print("--- Capstone Pipeline End-to-End Validation Guide ---")
    print("This script provides a guide for manually validating the complete capstone pipeline.")

    print("\nPrerequisites:")
    print("1. A fully configured ROS 2 Humble environment.")
    print("2. A running simulation (e.g., Isaac Sim) with a humanoid robot, ROS 2 bridge active, and Nav2 stack running.")
    print("3. All capstone ROS 2 nodes ready to be launched (`voice_command_interface`, `whisper_asr_node`, `llm_action_planner_node`, `capstone_perception_node`, `capstone_navigation_integration`, `capstone_manipulation_node`).")
    
    print("\nManual Validation Steps:")
    print("-------------------------")
    print("1. **Launch All Capstone Nodes:**")
    print("   In separate terminals, launch each of the required ROS 2 nodes for the capstone project. A ROS 2 launch file is highly recommended for this.")
    print("   Example (if you have a launch file): `ros2 launch capstone_pkg capstone_launch.py`")
    print("\n2. **Speak a Command:**")
    print("   Speak a complete command into your microphone, such as: \"Robot, find the red block and pick it up.\"")
    print("\n3. **Observe the Pipeline in Action:**")
    print("   *   **Whisper Node**: Check the terminal for the `whisper_asr_node` to see the transcribed text.")
    print("   *   **LLM Planner Node**: Check the terminal for the `llm_action_planner_node` to see the generated JSON action plan.")
    print("   *   **Navigation Node**: Check the `capstone_navigation_integration` node's output to see if it receives and acts on a navigation goal.")
    print("   *   **Perception Node**: Check the `capstone_perception_node` to see if it is triggered to find the object.")
    print("   *   **Manipulation Node**: Check the `capstone_manipulation_node` to see if it receives and acts on a grasp command.")
    print("\n4. **Observe the Robot in Simulation:**")
    print("   *   Watch the simulated robot in Isaac Sim or Gazebo. It should:")
    print("     a. Navigate towards the expected area.")
    print("     b. Pause to \"perceive\" the object.")
    print("     c. Move its arm to grasp the object.")

    print("\nIf the robot successfully executes the sequence of actions corresponding to your voice command, the end-to-end capstone pipeline is validated. (✓)")
    print("If the pipeline fails at any stage, check the terminal output of the respective node to debug the issue. (✗)")
    sys.exit(0)

if __name__ == '__main__':
    main()
