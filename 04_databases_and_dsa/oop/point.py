import math

class Point:
    def __init__(self, x=0, y=0):
        """Initialize the position of a new point. (This is taken from a module)"""
        self.move(x, y)

    def move(self, x, y):
        """Move the point to a new location in 2D space."""
        self.x = x
        self.y = y

    def reset(self):
        """Reset the point back to the geometric origin: 0, 0."""
        self.move(0, 0)

    def calculate_distance(self, other_point):
        """
        Calculate he distance from this point to a second point passed as a parameter.
        
        This function uses the pythagorean theorm to calculate the distance between two point
        """
        return math.sqrt((self.x-other_point.x)**2 + (self.y-other_point.y)**2)
    


class PointEX:
    def __init__(self, x=0, y=0):
        """Initialize the position of a new point. (This is taken from a module)(EX)"""
        self.move(x, y)

    def move(self, x, y):
        """Move the point to a new location in 2D space."""
        self.x = x
        self.y = y

    def reset(self):
        """Reset the point back to the geometric origin: 0, 0."""
        self.move(0, 0)

    def calculate_distance(self, other_point):
        """
        Calculate he distance from this point to a second point passed as a parameter.
        
        This function uses the pythagorean theorm to calculate the distance between two point
        """
        return math.sqrt((self.x-other_point.x)**2 + (self.y-other_point.y)**2)