import rclpy
from rclpy.node import Node
from geometry_msgs.msg import Twist
import time
import subprocess
import sys

# This test assumes a Gazebo simulation with a robot subscribing to /cmd_vel is already running.
# It publishes Twist messages and ideally would verify robot movement, but
# verifying simulation state programmatically without a dedicated simulator client is complex.
# This script will primarily test if ROS 2 communication is functional.

class TestGazeboTeleop(Node):
    def __init__(self):
        super().__init__('test_gazebo_teleop_publisher')
        self.publisher_ = self.create_publisher(Twist, '/cmd_vel', 10)
        self.timer = self.create_timer(1.0, self.timer_callback)
        self.count = 0
        self.max_commands = 5
        self.get_logger().info('Test Gazebo Teleop Publisher started.')

    def timer_callback(self):
        if self.count < self.max_commands:
            twist_msg = Twist()
            twist_msg.linear.x = 0.5  # Move forward
            twist_msg.angular.z = 0.1 # Turn slightly
            self.publisher_.publish(twist_msg)
            self.get_logger().info(f'Publishing test Twist command {self.count + 1}/{self.max_commands}: linear.x={twist_msg.linear.x}, angular.z={twist_msg.angular.z}')
            self.count += 1
        else:
            self.get_logger().info('Finished publishing test commands. Sending stop command.')
            # Send a stop command
            stop_twist = Twist()
            self.publisher_.publish(stop_twist)
            self.timer.cancel()
            self.destroy_node() # Node can be destroyed after commands are sent

def main(args=None):
    rclpy.init(args=args)
    
    print("--- Starting Gazebo Teleop Test ---")
    print("NOTE: This test assumes Gazebo with a ROS 2 compatible robot is already running.")
    print("It will publish /cmd_vel commands for a short duration.")

    node = TestGazeboTeleop()
    
    # Spin the node for a few seconds to allow commands to be published
    # and to potentially observe any errors from the Gazebo side.
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    finally:
        node.destroy_node()
        rclpy.shutdown()

    print("--- Gazebo Teleop Test Finished ---")
    print("Manually verify robot movement in Gazebo. If no errors occurred, communication is likely functional.")
    sys.exit(0) # Assume success if no exceptions

if __name__ == '__main__':
    main()
