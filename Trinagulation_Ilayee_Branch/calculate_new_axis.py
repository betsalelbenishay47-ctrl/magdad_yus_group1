import numpy as np
import functions_helper

SCAN_THETA_FOR_MIN = 50
SCAN_THETA_FOR_EDGES = 130
COMP_LENGTH = 35

def get_x_y_perry():
    left_edge_dist, right_edge_dist = functions_helper.find_jumps_edges_background(SCAN_THETA_FOR_EDGES)
    # that is min_distance in negative because of the axis system
    y = -functions_helper.find_min_across_theta(SCAN_THETA_FOR_MIN)
    
    # distance from in the x axis to the right edge
    k = np.sqrt(right_edge_dist ** 2 - np.abs(y) ** 2)

    # x value in the new axis system
    x = (COMP_LENGTH / 2) - k 
    return x, y