import rclpy
from rclpy.node import Node
from std_msgs.msg import String
import json
# from custom_interfaces.action import GraspObject # Example custom action

# This node simulates a manipulation module for grasping objects.

class ManipulationNode(Node):
    def __init__(self):
        super().__init__('capstone_manipulation_node')
        self.subscription = self.create_subscription(
            String,
            'manipulation_command', # Topic for receiving manipulation commands
            self.command_callback,
            10)
        self.get_logger().info('Capstone Manipulation Node initialized.')
        
        # In a real system, this would interface with a gripper controller or MoveIt 2
        self.gripper_state = "open"

    def command_callback(self, msg):
        try:
            command_data = json.loads(msg.data)
            action = command_data.get('action')
            if action == 'grasp':
                self.execute_grasp(command_data)
            elif action == 'release':
                self.execute_release()
            else:
                self.get_logger().warn(f'Unknown manipulation command: {action}')
        except json.JSONDecodeError:
            self.get_logger().error(f'Invalid JSON received on /manipulation_command: {msg.data}')

    def execute_grasp(self, command_data):
        target = command_data.get('target', 'unknown object')
        self.get_logger().info(f'Executing grasp for target: {target}')
        # Simulate grasp sequence
        # 1. Move to pre-grasp pose
        # 2. Approach object
        # 3. Close gripper
        # 4. Retreat
        self.gripper_state = "closed"
        self.get_logger().info(f'Gripper state is now: {self.gripper_state}')
        # In a real system, publish feedback on success/failure

    def execute_release(self):
        self.get_logger().info('Executing release command')
        self.gripper_state = "open"
        self.get_logger().info(f'Gripper state is now: {self.gripper_state}')
        # In a real system, publish feedback

def main(args=None):
    rclpy.init(args=args)
    node = ManipulationNode()
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    node.destroy_node()
    rclpy.shutdown()

if __name__ == '__main__':
    main()
