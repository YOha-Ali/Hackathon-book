import rclpy
from rclpy.node import Node
from geometry_msgs.msg import Twist
from std_msgs.msg import String # For simulated joint commands
import sys, select, termios, tty # For keyboard input

# Gazebo model spawning will typically be done via ROS 2 launch files
# For simplicity, this teleop script assumes a robot is already spawned
# and listens for Twist messages (for differential drive bases) or
# custom messages for joint commands.

# This example will focus on publishing Twist commands to a simulated
# differential drive robot, which is a common base for humanoids.
# For full humanoid control, specific joint controllers would be needed.

# Keyboard control mappings
msg = """
Reading from the keyboard and Publishing to Twist!
---------------------------
Moving around:
   u    i    o
   j    k    l
   m    ,    .

For Holonomic mode (linear only):
        q    w    e
        a    s    d
        z    x    c

anything else : stop

CTRL-C to quit
"""

moveBindings = {
        'i':(1,0,0,0),
        'o':(1,0,0,-1),
        'j':(0,0,0,1),
        'l':(0,0,0,-1),
        'u':(1,0,0,1),
        ',':(-1,0,0,0),
        '.':(-1,0,0,1),
        'm':(-1,0,0,-1),
        'O':(1,-1,0,0),
        'I':(1,0,0,0),
        'J':(0,1,0,0),
        'L':(0,-1,0,0),
        'U':(1,1,0,0),
        '>':(-1,0,0,0),
        'M':(-1,1,0,0),
        'P':(-1,-1,0,0),
        'k':(0,0,0,0),
    }

def getKey():
    tty.setraw(sys.stdin.fileno())
    rlist, _, _ = select.select([sys.stdin], [], [], 0.1)
    if rlist:
        key = sys.stdin.read(1)
    else:
        key = ''
    termios.tcsetattr(sys.stdin.fileno(), termios.TCSADRAIN, settings)
    return key

class GazeboTeleop(Node):
    def __init__(self):
        super().__init__('gazebo_humanoid_teleop')
        self.publisher_ = self.create_publisher(Twist, '/cmd_vel', 10) # Common topic for velocity commands
        self.timer = self.create_timer(0.1, self.publish_twist)
        self.target_linear_x = 0.0
        self.target_linear_y = 0.0
        self.target_angular_z = 0.0
        self.linear_speed = 0.5
        self.angular_speed = 1.0

    def publish_twist(self):
        twist = Twist()
        twist.linear.x = self.target_linear_x * self.linear_speed
        twist.linear.y = self.target_linear_y * self.linear_speed
        twist.angular.z = self.target_angular_z * self.angular_speed
        self.publisher_.publish(twist)

    def set_move(self, linear_x, linear_y, angular_z):
        self.target_linear_x = linear_x
        self.target_linear_y = linear_y
        self.target_angular_z = angular_z

def main(args=None):
    global settings
    settings = termios.tcgetattr(sys.stdin.fileno())

    rclpy.init(args=args)
    teleop_node = GazeboTeleop()
    
    print(msg)
    print("Linear Speed: %.2f, Angular Speed: %.2f" % (teleop_node.linear_speed, teleop_node.angular_speed))

    try:
        while rclpy.ok():
            key = getKey()
            if key in moveBindings.keys():
                x = moveBindings[key][0]
                y = moveBindings[key][1]
                th = moveBindings[key][3]
                teleop_node.set_move(x, y, th)
            elif (key == '\x03'): # Ctrl-C
                break
            else:
                teleop_node.set_move(0.0, 0.0, 0.0) # Stop if any other key is pressed

            rclpy.spin_once(teleop_node, timeout_sec=0.1)

    except Exception as e:
        print(e)
    finally:
        teleop_node.set_move(0.0, 0.0, 0.0)
        teleop_node.publish_twist() # Ensure robot stops
        teleop_node.destroy_node()
        rclpy.shutdown()
        termios.tcsetattr(sys.stdin.fileno(), termios.TCSADRAIN, settings)

if __name__ == '__main__':
    main()
