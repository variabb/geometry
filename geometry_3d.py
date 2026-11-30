DEFAULT_BODY = (5.0, 4.0, 3.0, 2.0)


def create_house(width, depth, height, roof):
    face = [(-width/2, 0), (width/2, 0), (width/2, height),
            (0, height+roof), (-width/2, height)]
    vertices = [(x, y, z) for y in (-depth/2, depth/2) for x, z in face]
    edges = [(base+i, base+(i+1)%5) for base in (0, 5) for i in range(5)]
    edges += [(i, i+5) for i in range(5)]
    return vertices, edges
