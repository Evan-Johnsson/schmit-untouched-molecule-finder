def get_coord_dict(filename):
    coord_dict = {}
    with open(filename) as file_object:
        for line in file_object:
            coord = [int(i) for i in line.split()] #This splits every line into a list with the form [molecule #, x, y, z].

            if coord[2] > 590:
                y_coords_1 = range(coord[2] + 1, 601)
                y_coords_2 = range(1, coord[2] + 12 - 601)
                coord[2] = set(y_coords_1) | set(y_coords_2) 
            else:
                coord[2] = set(range(coord[2] + 1, coord[2] + 12)) #This if-else creates the set of y-coords that the molecule spans, accounting for the wrapping behavior.
            xz_pair_value = [coord[0], coord[2]] 

            if (coord[1], coord[3]) in coord_dict:
                coord_dict[(coord[1], coord[3])].append(xz_pair_value)
            else:
                coord_dict[(coord[1], coord[3])] = []
                coord_dict[(coord[1], coord[3])].append(xz_pair_value)

    return coord_dict
#This function creates a dictionary of all the molecule's positions in the following format:
'''{
    (x0, z0): [[molecule #, {y_min ... y_max}], [molecule #, {y_min ... y_max}]...]
    (x1, z1): [[molecule #, {y_min ... y_max}], [molecule #, {y_min ... y_max}]...]
    ...
}'''
#This is to ensure that when a molecule is being compared, it is only checks the space directly next to it as opposed to the whole file.


def molecule_search(xz_coord_searched, y_coord_searched, coord_dict, untouched_molecules):

    touched_molecule = False
    y_coord_searched_max = max(y_coord_searched[1])
    x_candidate = xz_coord_searched[0]
    z_candidate = xz_coord_searched[1]
    point_candidate_1 = coord_dict.get((x_candidate + 1, z_candidate), [])
    point_candidate_2 = coord_dict.get((x_candidate - 1, z_candidate), [])
    point_candidate_3 = coord_dict.get((x_candidate, z_candidate + 1), [])
    point_candidate_4 = coord_dict.get((x_candidate, z_candidate - 1), [])
    point_candidates = [point_candidate_1, point_candidate_2, point_candidate_3, point_candidate_4] 
#This is a list of all the (x, z) coordinates that will the be checked for adjacency with the searched coordinate.

    point_candidate_5 = coord_dict.get((x_candidate, z_candidate), [])
#This is the point itself - This is scanned to see if any molecules are stacked directly atop one another.

    for point in point_candidates:
        for y_coord_candidate in point:
            if y_coord_searched[1] & y_coord_candidate[1]:
                touched_molecule = True
                
    for y_coord_candidate in point_candidate_5:
         if y_coord_searched_max + 1 == min(y_coord_candidate[1]):
            touched_molecule = True

    if not touched_molecule:
        untouched_molecules.append(y_coord_searched[0])
    return untouched_molecules
filename = "C:/Users/johns/OneDrive/College/physics_research/Energy40Length10implicit/Energy40Length10implicit/C0.400L10-run1-id-1-split-1.txt"
untouched_molecules = []
counter = 0
coord_dict = get_coord_dict(filename)
for xz_coord_searched in coord_dict:
    for y_coord_searched in coord_dict[xz_coord_searched]:
        touched_molecules = molecule_search(xz_coord_searched, y_coord_searched, coord_dict, untouched_molecules)
        counter += 1
        print(f"{counter} molecules have been searched.")
print(f'This is a list of the molecules that are untouched:\n{untouched_molecules}')
print(len(untouched_molecules))