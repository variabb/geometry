import math


def smooth_control_point(node, control):
    return tuple(2*p-a for p,a in zip(node,control))


def find_nodes(segments):
    incoming = {d:c for a,b,c,d in segments}
    return {a:(incoming[a],b) for a,b,c,d in segments if a in incoming}


def initial_smooth_nodes(points, nodes):
    result = set()
    for node,(a,b) in nodes.items():
        p = points[node]
        v = tuple(p[i]-points[a][i] for i in range(2))
        w = tuple(points[b][i]-p[i] for i in range(2))
        length = math.hypot(*v)*math.hypot(*w)
        if length and sum(x*y for x,y in zip(v,w))/length > 0.995:
            result.add(node)
    return result


def enforce_smoothness(points, nodes, smooth_nodes):
    for node in smooth_nodes:
        a,b = nodes[node]
        points[b] = smooth_control_point(points[node],points[a])


def move_point(points, nodes, smooth_nodes, index, position):
    if index in nodes:
        delta = tuple(position[i]-points[index][i] for i in range(2))
        for control in nodes[index]:
            points[control] = tuple(points[control][i]+delta[i] for i in range(2))
    points[index] = position
    for node in smooth_nodes:
        a,b = nodes[node]
        if index == a:
            points[b] = smooth_control_point(points[node],position)
        elif index == b:
            points[a] = smooth_control_point(points[node],position)
