import math
from contour_geometry import cubic_point


def surface_point(u, v, R):
    k = 1 + 0.5 * abs(math.sin(2*u))
    x = R * math.cos(u) * math.cos(v) * k
    y = R * math.sin(u) * math.cos(v) * k
    z = R * math.sin(v)
    if v > 0:
        z += R * (v / (math.pi/2))**5
    return x, y, z


def create_surface(R, step):
    nu, nv = math.ceil(360/step), math.ceil(180/step)
    return [[surface_point(2*math.pi*i/nu, -math.pi/2+math.pi*j/nv, R)
             for j in range(nv+1)] for i in range(nu+1)]


def map_contour(points, segments, tension, R, du, dv, angle):

    samples = [[cubic_point([points[i] for i in seg], j/60, tension)
                for j in range(61)] for seg in segments]
    flat = [p for line in samples for p in line]
    cx = (min(p[0] for p in flat)+max(p[0] for p in flat))/2
    cy = (min(p[1] for p in flat)+max(p[1] for p in flat))/2
    extent = max(math.hypot(x-cx,y-cy) for x,y in flat) or 1
    scale = 0.65/extent
    c, s = math.cos(angle), math.sin(angle)
    result = []
    for line in samples:
        mapped = []
        for x,y in line:
            x, y = (x-cx)*scale, (y-cy)*scale
            u = math.pi/4 + du + x*c-y*s
            v = dv + x*s+y*c
            mapped.append(surface_point(u,v,R))
        result.append(mapped)
    return result
