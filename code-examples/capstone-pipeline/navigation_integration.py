import rclpy
from rclpy.node import Node
from rclpy.action import ActionClient
from geometry_msgs.msg import PoseStamped
from nav2_msgs.action import NavigateToPose
import json
from std_msgs.msg import String

# This node acts as a simplified navigation integration module.
# It would typically be part of a larger orchestrator node.

class NavigationIntegrationNode(Node):
    def __init__(self):
        super().__init__('capstone_navigation_integration')
        self.nav_to_pose_client = ActionClient(self, NavigateToPose, 'navigate_to_pose')
        self.subscription = self.create_subscription(
            String,
            'navigation_goal', # A topic to receive navigation goals
            self.goal_callback,
            10)
        self.get_logger().info('Capstone Navigation Integration Node initialized.')

    def goal_callback(self, msg):
        try:
            goal_data = json.loads(msg.data)
            if 'target_pose' in goal_data:
                target_pose = goal_data['target_pose']
                self.send_navigation_goal(target_pose['x'], target_pose['y'])
        except json.JSONDecodeError:
            self.get_logger().error(f'Invalid JSON received on /navigation_goal: {msg.data}')

    def send_navigation_goal(self, x, y):
        self.get_logger().info(f'Sending navigation goal to (x={x}, y={y})')
        
        goal_pose = PoseStamped()
        goal_pose.header.frame_id = 'map'
        goal_pose.header.stamp = self.get_clock().now().to_msg()
        goal_pose.pose.position.x = x
        goal_pose.pose.position.y = y
        goal_pose.pose.orientation.w = 1.0 # No rotation

        nav_goal_msg = NavigateToPose.Goal()
        nav_goal_msg.pose = goal_pose

        self.nav_to_pose_client.wait_for_server()
        self.send_goal_future = self.nav_to_pose_client.send_goal_async(nav_goal_msg, feedback_callback=self.feedback_callback)
        self.send_goal_future.add_done_callback(self.goal_response_callback)

    def goal_response_callback(self, future):
        goal_handle = future.result()
        if not goal_handle.accepted:
            self.get_logger().info('Navigation goal rejected.')
            return
        self.get_logger().info('Navigation goal accepted.')
        self.get_result_future = goal_handle.get_result_async()
        self.get_result_future.add_done_callback(self.get_result_callback)

    def get_result_callback(self, future):
        result = future.result().result
        self.get_logger().info(f'Navigation result: {result}')

    def feedback_callback(self, feedback_msg):
        feedback = feedback_msg.feedback
        self.get_logger().info(f'Received navigation feedback: {feedback}')

def main(args=None):
    rclpy.init(args=args)
    node = NavigationIntegrationNode()
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    node.destroy_node()
    rclpy.shutdown()

if __name__ == '__main__':
    # This node requires the ROS 2 Nav2 stack to be running.
    main()
