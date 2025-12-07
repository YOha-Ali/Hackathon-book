import sys

def main():
    print("--- LLM Action Plan Generation Validation Guide ---")
    print("This script provides a guide for manually validating the LLM-based action planner's output.")

    print("\nPrerequisites:")
    print("1. The `llm_action_planner.py` ROS 2 node (`code-examples/vla-llm-whisper/llm_action_planner.py`) configured and ready to run.")
    print("2. ROS 2 Humble sourced in your terminal.")
    print("3. A mechanism to publish text to the `/transcribed_text` topic (e.g., using `ros2 topic pub` or the `whisper_asr_node`).")

    print("\nManual Validation Steps:")
    print("-------------------------")
    print("1. **Start the LLM Action Planner Node:**")
    print("   In a terminal, launch the action planner node:")
    print("   `ros2 run vla_llm_whisper_pkg llm_action_planner_node`")
    print("   (Note: `vla_llm_whisper_pkg` will be the package name for our `code-examples/vla-llm-whisper` directory after proper ROS 2 package setup.)")
    print("\n2. **Publish Text Commands:**")
    print("   In another terminal, publish various text commands to the `/transcribed_text` topic. Examples:")
    print("   ```bash")
    print("   ros2 topic pub /transcribed_text std_msgs/String \"data: 'move forward'\" -1")
    print("   ros2 topic pub /transcribed_text std_msgs/String \"data: 'turn left'\" -1")
    print("   ros2 topic pub /transcribed_text std_msgs/String \"data: 'pick up the red block'\" -1")
    print("   ros2 topic pub /transcribed_text std_msgs/String \"data: 'stop the robot'\" -1")
    print("   ros2 topic pub /transcribed_text std_msgs/String \"data: 'what time is it?'\" -1")
    print("   ```")
    print("\n3. **Observe Generated Action Plans:**")
    print("   *   Observe the terminal output of the `llm_action_planner_node`. You should see `INFO` messages with the generated JSON action plans.")
    print("   *   You can also listen to the `/robot_action_plan_debug` topic (or `/robot_action_plan` if using a custom message) using `ros2 topic echo /robot_action_plan_debug`.")

    print("\nIf the generated action plans (JSON output) logically correspond to the input text commands, the LLM action planner is functioning as expected. (✓)")
    print("If not, review the `generate_action_plan_with_llm_placeholder` function in `llm_action_planner.py` and ensure your LLM setup is correct. (✗)")
    sys.exit(0)

if __name__ == '__main__':
    main()
