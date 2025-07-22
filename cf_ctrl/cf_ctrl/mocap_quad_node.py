import rclpy
from rclpy.node import Node
from geometry_msgs.msg import PoseStamped


class Controller(Node):
    def __init__(self):
        super().__init__('mocap_ctrl_node')

        self.subscription = self.create_subscription(
            PoseStamped,
            '/mocap/body1/pose',
            self.mocap_pose,
            10
        )

        self.x = 0.0
        self.y = 0.0
        self.z = 0.0
        self.qx = 0.0
        self.qy = 0.0
        self.qz = 0.0
        self.qw = 0.0

        # ctrl loop
        freq = 100
        timer_period = 1/freq
        self.timer = self.create_timer(timer_period, self.ctrl_loop)

        self.get_logger().info("Mocap ctrl node started")

    def mocap_pose(self, msg):
        self.x = msg.pose.position.x
        self.y = msg.pose.position.y
        self.z = msg.pose.position.z
        self.qx = msg.pose.orientation.x
        self.qy = msg.pose.orientation.y
        self.qz = msg.pose.orientation.z
        self.qw = msg.pose.orientation.w

    def ctrl_loop(self):
        # code 
        pass


def main(args=None):
    rclpy.init(args=args)
    node = Controller()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()
