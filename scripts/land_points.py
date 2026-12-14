"""Simplified global continent polygons for generating 3D dotted globe points."""

# Each polygon is a list of (lat, lon) vertices outlining major landmasses.
LAND_POLYGONS = [
    # North America
    [(70, -162), (71, -135), (69, -105), (63, -90), (60, -78), (53, -56), (45, -64),
     (41, -70), (35, -75), (25, -80), (30, -85), (28, -96), (20, -97), (21, -87),
     (15, -84), (9, -78), (8, -83), (14, -92), (19, -104), (24, -108), (32, -117),
     (38, -123), (48, -125), (56, -134), (60, -148), (62, -165)],
    # Greenland
    [(82, -35), (81, -18), (74, -20), (68, -32), (60, -44), (65, -52), (74, -56), (79, -66)],
    # South America
    [(11, -74), (10, -62), (6, -53), (0, -50), (-5, -35), (-13, -38), (-23, -42),
     (-34, -53), (-42, -64), (-54, -68), (-53, -74), (-41, -74), (-30, -71),
     (-18, -71), (-5, -81), (4, -77)],
    # Europe (mainland + Iberia + Italy + Scandinavia)
    [(36, -9), (43, -9), (44, -2), (48, -5), (51, 2), (54, 8), (58, 5), (63, 6),
     (70, 20), (70, 30), (66, 40), (68, 60), (55, 60), (47, 40), (44, 29),
     (40, 26), (37, 22), (40, 18), (38, 15), (44, 12), (43, 6), (39, 0), (36, -5)],
    # UK & Ireland
    [(58, -5), (57, -2), (51, 1), (50, -5), (54, -8), (55, -6)],
    # Africa
    [(35, -6), (37, 10), (32, 15), (31, 32), (22, 37), (12, 44), (11, 51), (2, 45),
     (-10, 40), (-25, 35), (-34, 25), (-34, 18), (-22, 14), (-10, 13), (4, 9),
     (5, -5), (8, -13), (15, -17), (26, -14)],
    # Madagascar
    [(-12, 49), (-16, 50), (-25, 47), (-25, 44), (-16, 45)],
    # Asia (Middle East, India, East & SE Asia, Siberia)
    [(42, 28), (41, 41), (37, 36), (30, 34), (13, 44), (17, 55), (25, 56), (25, 67),
     (22, 69), (8, 77), (16, 81), (22, 89), (20, 93), (14, 98), (2, 103), (8, 105),
     (21, 107), (23, 117), (31, 122), (38, 122), (35, 129), (42, 131), (52, 141),
     (60, 145), (65, 175), (71, 175), (73, 135), (76, 104), (72, 72), (69, 60),
     (55, 60), (47, 42)],
    # Japan
    [(44, 145), (40, 142), (35, 140), (32, 131), (36, 136), (41, 140)],
    # Indonesia / Maritime SE Asia (Sumatra, Borneo, Java)
    [(5, 95), (-6, 105), (-8, 115), (-7, 106), (0, 99)],
    [(6, 117), (1, 118), (-3, 115), (-3, 110), (2, 109)],
    # Australia
    [(-12, 131), (-12, 142), (-20, 149), (-28, 153), (-37, 150), (-38, 141),
     (-32, 132), (-34, 115), (-22, 114), (-15, 124)],
]


def _point_in_poly(lat: float, lon: float, poly: list[tuple[float, float]]) -> bool:
    inside = False
    n = len(poly)
    j = n - 1
    for i in range(n):
        yi, xi = poly[i]
        yj, xj = poly[j]
        if ((yi > lat) != (yj > lat)) and (
            lon < (xj - xi) * (lat - yi) / ((yj - yi) or 1e-9) + xi
        ):
            inside = not inside
        j = i
    return inside


def generate_land_points(lat_step: float = 5.0, lon_step: float = 6.0) -> list[tuple[float, float]]:
    """Return a clean grid of (lat, lon) points falling on world landmasses."""
    points: list[tuple[float, float]] = []
    lat = -55.0
    while lat <= 75.0:
        # Scale longitude spacing by cos(lat) so dots stay evenly spaced on the sphere.
        cos_lat = max(0.3, abs(__import__("math").cos(__import__("math").radians(lat))))
        step = lon_step / cos_lat
        lon = -175.0
        while lon <= 178.0:
            if any(_point_in_poly(lat, lon, poly) for poly in LAND_POLYGONS):
                points.append((round(lat, 2), round(lon, 2)))
            lon += step
        lat += lat_step
    return points
