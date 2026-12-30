from functions_helper import find_jumps_edges_background_method
import numpy as np

COMP_LENGTH = 35

angles = [
    4.5, 9.0, 13.5, 18.0, 22.5, 27.0, 31.5,
    36.0, 40.5, 45.0, 49.5, 54.0, 58.5, 63.0,
    67.5, 72.0, 76.5, 81.0, 85.5, 90.0, 94.5,
    99.0, 103.5, 108.0, 112.5, 117.0, 121.5,
    126.0, 130.5
]

dists = [
    None, None, None, None, None, None,
    133.5, 30.77, 27.97, 25.93, 25.77,
    25.8, 26.1, 26.57, 27.57, 30.2,
    32.07, 32.67, 34.83, 38.27, None,
    90.57, 145.1, 143.0, 138.87, 136.73,
    129.8, 120.67, 115.37
]

zipped = [(angle, dist) for angle, dist in zip(angles, dists) if dist is not None]
new_angles=[]
new_dists=[]
for i in zipped:
	new_angles.append(i[0])
	new_dists.append(i[1]+3)

ldi, rdi = find_jumps_edges_background_method(new_dists, new_angles)
left_edge_dist, right_edge_dist = new_dists[ldi], new_dists[rdi]
y = min(new_dists) + 3

y = -y
# distance from in the x axis to the right edge
k = np.sqrt(right_edge_dist ** 2 - np.abs(y) ** 2)

# x value in the new axis system
x = (COMP_LENGTH / 2) - k 

print(f'left edge:{left_edge_dist}, right_edge:{right_edge_dist}, y:{y}, x:{x}')


