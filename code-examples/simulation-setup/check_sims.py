import subprocess
import sys
import os

def check_gazebo_installation():
    """
    Checks if Gazebo (ign-gazebo or gazebo executable) is installed and runnable.
    """
    print("--- Gazebo Installation Check ---")
    try:
        # For ROS 2 Humble, often ign-gazebo (Ignition Gazebo) is used.
        # Check for ign gazebo
        result = subprocess.run(['ign', 'gazebo', '--version'], capture_output=True, text=True, check=False)
        if result.returncode == 0:
            print(f"Ignition Gazebo found: {result.stdout.strip()} (✓)")
            return True
        else:
            # Fallback to classic gazebo
            result = subprocess.run(['gazebo', '--version'], capture_output=True, text=True, check=False)
            if result.returncode == 0:
                print(f"Classic Gazebo found: {result.stdout.strip()} (✓)")
                return True
            else:
                print("Neither 'ign gazebo' nor 'gazebo' command found. (✗)")
                print("Please ensure Gazebo is installed and accessible in your PATH.")
                return False
    except FileNotFoundError:
        print("Neither 'ign' nor 'gazebo' command found. (✗)")
        print("Please ensure Gazebo is installed and accessible in your PATH.")
        return False
    except Exception as e:
        print(f"An unexpected error occurred during Gazebo check: {e} (✗)")
        return False

def check_isaac_sim_installation():
    """
    Provides guidance for checking Isaac Sim installation as it's not a simple CLI command.
    """
    print("\n--- NVIDIA Isaac Sim Installation Check ---")
    print("NVIDIA Isaac Sim does not have a simple command-line executable for version checking.")
    print("Please verify your Isaac Sim installation manually by following these steps:")
    print("1. Launch NVIDIA Omniverse Launcher.")
    print("2. Ensure Isaac Sim is listed as 'Installed' in the 'Library' tab.")
    print("3. Launch Isaac Sim from the Omniverse Launcher.")
    print("4. Inside Isaac Sim, try to open a new stage or load a basic robot asset (e.g., Franka Panda).")
    print("If Isaac Sim launches and functions correctly, your installation is successful. (✓)")
    print("Otherwise, please refer to the official NVIDIA Isaac Sim documentation for troubleshooting. (✗)")
    return True # We can't automate this check fully, so assume user will follow manual steps

if __name__ == "__main__":
    gazebo_ok = check_gazebo_installation()
    isaac_sim_ok = check_isaac_sim_installation()

    if gazebo_ok and isaac_sim_ok:
        print("\nBasic simulation environment validation successful! Please perform manual Isaac Sim checks.")
        sys.exit(0)
    else:
        print("\nSimulation environment validation failed. Please review the issues above.")
        sys.exit(1)
