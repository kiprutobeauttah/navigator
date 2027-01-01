from collections import deque
from dataclasses import dataclass
from typing import List, Tuple

@dataclass
class Point:
    x: int
    y: int
    
    def __eq__(self, other):
        return self.x == other.x and self.y == other.y
    
    def __hash__(self):
        return hash((self.x, self.y))

class PathFinder:
    def __init__(self, width: int, height: int):
        self.width = width
        self.height = height
        self.obstacles = [[False] * width for _ in range(height)]
    
    def set_obstacle(self, x: int, y: int, is_obstacle: bool):
        if 0 <= x < self.width and 0 <= y < self.height:
            self.obstacles[y][x] = is_obstacle
    
    def is_obstacle(self, x: int, y: int) -> bool:
        if not (0 <= x < self.width and 0 <= y < self.height):
            return True
        return self.obstacles[y][x]
    
    def find_path(self, start: Point, end: Point) -> List[Point]:
        """BFS pathfinding algorithm"""
        if self.is_obstacle(start.x, start.y) or self.is_obstacle(end.x, end.y):
            return []
        
        if start == end:
            return [start]
        
        queue = deque([(start, [start])])
        visited = {start}
        directions = [(0, 1), (1, 0), (0, -1), (-1, 0)]  # down, right, up, left
        
        while queue:
            current, path = queue.popleft()
            
            for dx, dy in directions:
                next_x, next_y = current.x + dx, current.y + dy
                next_point = Point(next_x, next_y)
                
                if next_point == end:
                    return path + [end]
                
                if (next_point not in visited and 
                    not self.is_obstacle(next_x, next_y)):
                    visited.add(next_point)
                    queue.append((next_point, path + [next_point]))
        
        return []
