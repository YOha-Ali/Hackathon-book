import subprocess
import sys

def check_ros2_humble_installation():
    """
    Checks if ROS 2 Humble is installed and sourced correctly.
    """
    print("--- ROS 2 Humble Installation Check ---")

    # Check for ROS_DISTRO environment variable
    try:
        ros_distro = subprocess.check_output(['bash', '-c', 'echo $ROS_DISTRO'], text=True).strip()
        print(f"ROS_DISTRO: {ros_distro}")
        if "humble" in ros_distro.lower():
            print("ROS_DISTRO set to Humble. (✓)")
        else:
            print("ROS_DISTRO not set to Humble. (✗)")
            print("Please ensure ROS 2 Humble environment is sourced (e.g., 'source /opt/ros/humble/setup.bash').")
            return False
    except subprocess.CalledProcessError:
        print("ROS_DISTRO environment variable not found. (✗)")
        print("Please ensure ROS 2 Humble environment is sourced (e.g., 'source /opt/ros/humble/setup.bash').")
        return False

    # Try running a basic ROS 2 command
    try:
        print("Attempting to run 'ros2 doctor'...")
        result = subprocess.run(['ros2', 'doctor'], capture_output=True, text=True, check=True)
        print("'ros2 doctor' executed successfully. (✓)")
        # Optionally, print some doctor output
        # print(result.stdout[:500] + "...") # Print first 500 chars

        print("Attempting to list ROS 2 nodes...")
        result_nodes = subprocess.run(['ros2', 'node', 'list'], capture_output=True, text=True, check=True)
        print("ROS 2 nodes listed successfully (even if empty). (✓)")

        return True

    except FileNotFoundError:
        print("'ros2' command not found. (✗)")
        print("Please ensure ROS 2 Humble environment is sourced and 'ros2' is in your PATH.")
        return False
    except subprocess.CalledProcessError as e:
        print(f"Error running 'ros2 doctor': (✗)")
        print(e.stderr)
        return False
    except Exception as e:
        print(f"An unexpected error occurred: {e} (✗)")
        return False

if __name__ == "__main__":
    if check_ros2_humble_installation():
        print("\nROS 2 Humble validation successful!")
        sys.exit(0)
    else:
        print("\nROS 2 Humble validation failed. Please check your installation and environment setup.")
        sys.exit(1)
