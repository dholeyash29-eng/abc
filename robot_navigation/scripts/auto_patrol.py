#!/usr/bin/env python3

import rclpy
from rclpy.node import Node
from rclpy.action import ActionClient
from nav2_msgs.action import NavigateToPose
from action_msgs.msg import GoalStatus

class AutonomousPatrol(Node):
    def __init__(self):
        super().__init__('autonomous_patrol')
        self._action_client = ActionClient(self, NavigateToPose, 'navigate_to_pose')
        
        # Defining patrol waypoints (X and Y coordinates) for all rooms and return point
        self.waypoints = [
            [2.523, 3.152],   # Room 1 waypoint
            [3.383, -2.531],  # Room 2 waypoint
            [-2.783, -3.241], # Room 3 waypoint
            [-3.112, 2.786],  # Room 4 waypoint
            [0.0, 0.0]        # Return to start point
        ]
        self.current_waypoint_index = 0
        self.send_next_goal()

    def send_next_goal(self):
        if self.current_waypoint_index >= len(self.waypoints):
            self.get_logger().info('All rooms patrolled successfully! Restarting patrol loop...')
            self.current_waypoint_index = 0

        point = self.waypoints[self.current_waypoint_index]
        self.get_logger().info(f'Navigating to Room Waypoint -> X={point[0]}, Y={point[1]}')

        self._action_client.wait_for_server()
        goal_msg = NavigateToPose.Goal()
        goal_msg.pose.header.frame_id = 'map'
        goal_msg.pose.header.stamp = self.get_clock().now().to_msg()
        
        goal_msg.pose.pose.position.x = point[0]
        goal_msg.pose.pose.position.y = point[1]
        goal_msg.pose.pose.orientation.w = 1.0  # Straight orientation

        # Send goal and track result asynchronously
        self._send_goal_future = self._action_client.send_goal_async(
            goal_msg,
            feedback_callback=self.feedback_callback
        )
        self._send_goal_future.add_done_callback(self.goal_response_callback)

    def goal_response_callback(self, future):
        goal_handle = future.result()
        if not goal_handle.accepted:
            self.get_logger().info('Goal rejected by Nav2 :(')
            return

        self._get_result_future = goal_handle.get_result_async()
        self._get_result_future.add_done_callback(self.get_result_callback)

    def get_result_callback(self, future):
        result = future.result().status
        if result == GoalStatus.STATUS_SUCCEEDED:
            self.get_logger().info('Successfully reached the room! Moving to next room...')
        else:
            self.get_logger().info(f'Goal finished with status: {result}')
        
        # Proceed to the next waypoint after reaching the current one
        self.current_waypoint_index += 1
        self.send_next_goal()

    def feedback_callback(self, feedback_msg):
        pass

def main(args=None):
    rclpy.init(args=args)
    patrol_node = AutonomousPatrol()
    try:
        rclpy.spin(patrol_node)
    except KeyboardInterrupt:
        pass
    rclpy.shutdown()

if __name__ == '__main__':
    main()