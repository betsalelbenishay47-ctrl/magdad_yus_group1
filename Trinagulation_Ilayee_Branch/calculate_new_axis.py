import numpy as np
import functions_helper

SCAN_THETA = 130
COMP_LENGTH = 35

def get_x_y_perry():
    left_edge_dist, right_edge_dist, y = functions_helper.find_min_and_edges(SCAN_THETA)
    # that is min_distance in negative because of the axis system
    
    
    y = -y
    # distance from in the x axis to the right edge
    k = np.sqrt(right_edge_dist ** 2 - np.abs(y) ** 2)

    # x value in the new axis system
    x = (COMP_LENGTH / 2) - k 
    
    print(f'left edge:{left_edge_dist}, right_edge:{right_edge_dist}, y:{y}, x:{x}')
    return x, y
