import rclpy
from rclpy.node import Node
from std_msgs.msg import Float32
from nav_msgs.msg import Odometry, Path

#####################################################################
####          Skeleton code for controller node                  ####
####    Feel free to change/ add functions as you wish           ####
####    You can also change the arguments of the functions       ####
####    Note: Don't alter the node name                          ####
#####################################################################

class Controller(Node):
    def __init__(self):
        super().__init__('controller')
        
        ### Initialize publishers and subscribers here ###

    def stateCallback(self, state:Odometry):
        
        ### Call back function for state message ###

        pass

    def pathCallback(self, path:Path):
        
        ### Call back function for path message ###
        
        pass

    def pidController(self):
        
        ###            Implement PID controller here                   ###
        #          Take as an input the current state of the car         #
        #                   Return acceleration                          #

        pass
    
    def searchTargetPoint(self):
        
        ###           Search for target point in the given path               ###
        #       Take as an input the current state of the car & waypoints       #
        #                   Return index of target point                        #
        
        pass
    
    def purePursuit(self):
        
        ###              Implement pure pursuit controller here               ###
        #            Take as an input the current state of the car,             #
        #                     waypoints & targetIndex                           #
        #                      Return steering angle                            #
        
        pass


def main(args=None):
    rclpy.init(args=args)
    controller = Controller()
    rclpy.spin(controller)
    controller.destroy_node()
    rclpy.shutdown()       
