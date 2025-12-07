import rclpy
from rclpy.node import Node
from sensor_msgs.msg import Image
from std_msgs.msg import String # For publishing object locations
# from custom_interfaces.srv import FindObject # Example service definition

# This node simulates a perception module that can "find" objects.
# In a real system, this would subscribe to an image topic and run an AI model.

class PerceptionNode(Node):
    def __init__(self):
        super().__init__('capstone_perception_node')
        # self.find_object_service = self.create_service(FindObject, 'find_object', self.find_object_callback)
        self.get_logger().info('Capstone Perception Node initialized. Ready to find objects.')

        # For demonstration, let's have it periodically "detect" an object
        self.timer = self.create_timer(10.0, self.periodic_detection)
        self.object_location_publisher = self.create_publisher(String, 'detected_object_location', 10)
        self.detected_objects = {
            "red_block": {"x": 1.5, "y": 2.0, "z": 0.5},
            "blue_ball": {"x": -1.0, "y": 3.5, "z": 0.5},
        }

    # def find_object_callback(self, request, response):
    #     self.get_logger().info(f'Received request to find object: "{request.object_name}"')
    #     if request.object_name in self.detected_objects:
    #         location = self.detected_objects[request.object_name]
    #         response.success = True
    #         response.pose.position.x = location["x"]
    #         response.pose.position.y = location["y"]
    #         response.pose.position.z = location["z"]
    #         self.get_logger().info(f'Found {request.object_name} at {location}')
    #     else:
    #         response.success = False
    #         self.get_logger().info(f'Could not find {request.object_name}')
    #     return response

    def periodic_detection(self):
        # Simulate detecting a "red_block"
        object_name = "red_block"
        if object_name in self.detected_objects:
            location = self.detected_objects[object_name]
            location_str = f'{{"object": "{object_name}", "location": {{"x": {location["x"]}, "y": {location["y"]}, "z": {location["z"]}}}}}'
            msg = String()
            msg.data = location_str
            self.object_location_publisher.publish(msg)
            self.get_logger().info(f'Periodically detected {object_name} at {location}.')

def main(args=None):
    rclpy.init(args=args)
    node = PerceptionNode()
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    node.destroy_node()
    rclpy.shutdown()

if __name__ == '__main__':
    main()
