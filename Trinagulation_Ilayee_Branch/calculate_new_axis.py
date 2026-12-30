import numpy as np
import functions_helper

SCAN_THETA = 130
COMP_LENGTH = 35

MATAL_BIAS = 3
EXTRA_MINIMUM_MATAL_BIAS = 3

def get_x_y_perry():
    #left_edge_dist_raw, right_edge_dist_raw, y_raw = functions_helper.find_min_and_edges(SCAN_THETA)
    left_edge_dist_raw, right_edge_dist_raw, y_raw = 34.4, 	39.4, 22.86
    # that is min_distance in negative because of the axis system
    
    left_edge_dist = left_edge_dist_raw + MATAL_BIAS
    right_edge_dist = right_edge_dist_raw + MATAL_BIAS
    y = y_raw + MATAL_BIAS + EXTRA_MINIMUM_MATAL_BIAS
    
    y = -y
    # distance from in the x axis to the right edge
    k = np.sqrt(right_edge_dist ** 2 - np.abs(y) ** 2)

    # x value in the new axis system
    x = (COMP_LENGTH / 2) - k 
    
    print(f'left edge:{left_edge_dist}, right_edge:{right_edge_dist}, y:{y}, x:{x}')
    return x, y
