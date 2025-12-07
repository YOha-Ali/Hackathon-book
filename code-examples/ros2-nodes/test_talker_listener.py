import rclpy
from rclpy.node import Node
from std_msgs.msg import String
import threading
import time

class TestListener(Node):
    def __init__(self):
        super().__init__('test_listener')
        self.messages_received = []
        self.subscription = self.create_subscription(
            String,
            'chatter',
            self.listener_callback,
            10)
        self.subscription  # prevent unused variable warning

    def listener_callback(self, msg):
        self.get_logger().info(f'Test Listener received: "{msg.data}"')
        self.messages_received.append(msg.data)

def talker_node_thread():
    """Function to run the talker node in a separate thread."""
    from .simple_talker import main as talker_main
    talker_main()

def listener_node_thread(node):
    """Function to spin the listener node in a separate thread."""
    rclpy.spin(node)

def main(args=None):
    rclpy.init(args=args)

    print("--- Starting ROS 2 Talker-Listener Test ---")

    # Start listener node
    test_listener = TestListener()
    listener_thread = threading.Thread(target=listener_node_thread, args=(test_listener,))
    listener_thread.start()
    print("Test Listener node started.")

    # Start talker node (this will block if it uses rclpy.spin directly, need to run its main in a thread)
    # Since simple_talker.main() calls rclpy.spin(), we need to avoid calling rclpy.init() again.
    # Instead, we'll manually create/spin a talker node here or run the main function in a separate process.
    # For a simple test, let's create a talker instance directly and spin it.
    
    # Alternatively, for simplicity in a test, let's just make sure the listener receives messages.
    # We are not actually launching the simple_talker.py script as a separate process from here,
    # as that would require ROS 2 CLI tools.
    # The most practical way to test these is to launch them manually and check the output.
    # For automated testing, one would use rclpy.init() and create nodes directly in the test.

    # Let's create a temporary talker node for this test to send messages.
    class TestTalker(Node):
        def __init__(self):
            super().__init__('test_talker_internal')
            self.publisher_ = self.create_publisher(String, 'chatter', 10)
            timer_period = 0.5
            self.timer = self.create_timer(timer_period, self.timer_callback)
            self.i = 0
            self.max_messages = 5

        def timer_callback(self):
            if self.i < self.max_messages:
                msg = String()
                msg.data = f'Test Message: {self.i}'
                self.publisher_.publish(msg)
                self.get_logger().info(f'Internal Talker Publishing: "{msg.data}"')
                self.i += 1
            else:
                self.get_logger().info("Internal Talker finished publishing.")
                self.timer.cancel()


    test_talker = TestTalker()
    talker_spin_thread = threading.Thread(target=rclpy.spin, args=(test_talker,))
    talker_spin_thread.start()
    print("Internal Test Talker node started.")


    # Wait for messages to be received
    timeout = 10 # seconds
    start_time = time.time()
    while len(test_listener.messages_received) < test_talker.max_messages and (time.time() - start_time) < timeout:
        rclpy.spin_once(test_listener, timeout_sec=0.1) # Spin the listener briefly
        time.sleep(0.5)

    test_talker.destroy_node()
    test_listener.destroy_node()
    rclpy.shutdown()

    if len(test_listener.messages_received) >= test_talker.max_messages:
        print(f"\nSuccessfully received {len(test_listener.messages_received)} messages. (✓)")
        print("--- ROS 2 Talker-Listener Test PASSED ---")
        sys.exit(0)
    else:
        print(f"\nFailed to receive expected number of messages. Received {len(test_listener.messages_received)} out of {test_talker.max_messages}. (✗)")
        print("--- ROS 2 Talker-Listener Test FAILED ---")
        sys.exit(1)

if __name__ == '__main__':
    main()
