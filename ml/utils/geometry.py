from shapely.geometry import Polygon
import math

def check_intersection(box, polygon_coords):
    """
    Checks if a bounding box [x1, y1, x2, y2] intersects a polygon.
    """
    poly = Polygon(polygon_coords)
    box_poly = Polygon([
        (box[0], box[1]),
        (box[2], box[1]),
        (box[2], box[3]),
        (box[0], box[3])
    ])
    return box_poly.intersects(poly)

def calculate_angle(p1, p2):
    """
    Calculates the direction angle in degrees between two points.
    """
    dx = p2[0] - p1[0]
    dy = p2[1] - p1[1]
    return math.degrees(math.atan2(dy, dx))
