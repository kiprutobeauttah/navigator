from PyQt6.QtWidgets import QWidget
from PyQt6.QtGui import QPainter, QPen, QColor, QFont, QBrush, QIcon
from PyQt6.QtCore import Qt, QRect
from pathFinder import Point
import random 

class NavigatorWidget(QWidget):
    def __init__(self, grid_width: int = 10, grid_height: int = 10, cell_size: int = 40):
        super().__init__()
        self.grid_width = grid_width
        self.grid_height = grid_height
        self.cell_size = cell_size
        self.path = []
        self.destination = None
        self.start_point = Point(0, 0)
        self.setMinimumSize(grid_width * cell_size + 40, grid_height * cell_size + 40)
        
        # Define room layout (50 rooms in a grid)
        self.rooms = self._create_rooms()
        self.obstacles = set()
        
        # Hover state
        self.hovered_room = None
        self.setMouseTracking(True)
    
    def _create_rooms(self) -> dict:
        """Create 50 rooms in a grid layout"""
        rooms = {}
        room_id = 1

        

    def _create_rooms(self) -> dict:
        """Create 50 rooms with randomized positions."""
        rooms = {}

        # Create every grid position (10 columns × 5 rows = 50 cells)
        positions = [(x, y) for y in range(5) for x in range(10)]

        # Shuffle the positions
        random.shuffle(positions)

        # Assign shuffled positions to room IDs
        for room_id, (x, y) in enumerate(positions, start=1):
            rooms[room_id] = {
                "x": x,
                "y": y,
                "label": f"Room {room_id}",
            }

        return rooms
    
    '''
    def _create_rooms(self) -> dict:
        """Create 50 rooms in a grid layout"""
        rooms = {}
        room_id = 1
        
        for y in range(5):
            for x in range(10):
                if room_id <= 50:
                    rooms[room_id] = {
                        'x': x,
                        'y': y,
                        'label': f'Room {room_id}'
                    }
                    room_id += 1
        
        return rooms

    '''
# RANDOMIZING THE COORDIMNATES PLACEMENT

 

    
    def set_path(self, path):
        self.path = path
        self.update()
    
    def set_destination(self, destination: Point):
        self.destination = destination
        self.update()
    
    def get_room_center(self, room_id: int) -> Point:
        """Get center coordinates of a room"""
        if room_id in self.rooms:
            room = self.rooms[room_id]
            x = room['x'] * self.cell_size + self.cell_size // 2 + 20
            y = room['y'] * self.cell_size + self.cell_size // 2 + 20
            return Point(room['x'], room['y'])
        return None
    
    def paintEvent(self, event):
        painter = QPainter(self)
        painter.setRenderHint(QPainter.RenderHint.Antialiasing)
        
        # Draw grid background with subtle gradient
        painter.fillRect(self.rect(), QColor(235, 235, 240))
        
        # Draw rooms
        self._draw_rooms(painter)
        
        # Draw path
        self._draw_path(painter)
        
        # Draw destination highlight
        if self.destination:
            self._draw_destination(painter)
        
        # Draw hover details panel
        if self.hovered_room is not None:
            self._draw_hover_panel(painter)
    
    def _draw_rooms(self, painter: QPainter):
        """Draw all rooms in grid with skeuomorphic styling"""
        grid_offset_x = 20
        grid_offset_y = 20
        
        for room_id, room in self.rooms.items():
            x = grid_offset_x + room['x'] * self.cell_size
            y = grid_offset_y + room['y'] * self.cell_size
            
            is_hovered = room_id == self.hovered_room
            
            # Draw room with skeuomorphic 3D effect
            if is_hovered:
                # Hovered state - elevated effect
                painter.setPen(QPen(QColor(50, 50, 50), 2))
                painter.fillRect(x, y, self.cell_size, self.cell_size, QColor(255, 250, 240))
                
                # Shadow effect (inner shadow for depth)
                shadow_pen = QPen(QColor(180, 180, 180), 1)
                painter.setPen(shadow_pen)
                painter.drawLine(x + 2, y + 2, x + self.cell_size - 2, y + 2)
                painter.drawLine(x + 2, y + 2, x + 2, y + self.cell_size - 2)
                
                # Highlight (top-left)
                highlight_pen = QPen(QColor(255, 255, 255), 1)
                painter.setPen(highlight_pen)
                painter.drawLine(x + 1, y + 1, x + self.cell_size - 1, y + 1)
                painter.drawLine(x + 1, y + 1, x + 1, y + self.cell_size - 1)
                
                # Border with embossed effect
                painter.setPen(QPen(QColor(100, 100, 100), 2))
                painter.drawRect(x, y, self.cell_size, self.cell_size)
                
                # Add subtle inner borders for depth
                painter.setPen(QPen(QColor(200, 200, 200), 1))
                painter.drawRect(x + 1, y + 1, self.cell_size - 2, self.cell_size - 2)
            else:
                # Normal state
                painter.setPen(QPen(QColor(120, 120, 120), 1.5))
                painter.fillRect(x, y, self.cell_size, self.cell_size, QColor(250, 250, 250))
                
                # Subtle shadow bottom-right
                shadow_pen = QPen(QColor(200, 200, 200), 1)
                painter.setPen(shadow_pen)
                painter.drawLine(x + 1, y + self.cell_size - 1, x + self.cell_size - 1, y + self.cell_size - 1)
                painter.drawLine(x + self.cell_size - 1, y + 1, x + self.cell_size - 1, y + self.cell_size - 1)
                
                # Light border
                painter.setPen(QPen(QColor(150, 150, 150), 1))
                painter.drawRect(x, y, self.cell_size, self.cell_size)
            
            # Draw room number with appropriate styling
            painter.setPen(QColor(40, 40, 40) if is_hovered else QColor(80, 80, 80))
            font = QFont()
            font.setPointSize(7 if is_hovered else 6)
            font.setBold(is_hovered)
            painter.setFont(font)
            painter.drawText(x + 5, y + 5, self.cell_size - 10, self.cell_size - 10,
                           Qt.AlignmentFlag.AlignCenter | Qt.AlignmentFlag.AlignVCenter,
                           str(room_id))
    
    def _draw_path(self, painter: QPainter):
        """Draw the calculated path in blue"""
        if not self.path:
            return
        
        grid_offset_x = 20
        grid_offset_y = 20
        
        painter.setPen(QPen(QColor(0, 100, 200), 3))
        
        for i in range(len(self.path) - 1):
            x1 = grid_offset_x + self.path[i].x * self.cell_size + self.cell_size // 2
            y1 = grid_offset_y + self.path[i].y * self.cell_size + self.cell_size // 2
            x2 = grid_offset_x + self.path[i + 1].x * self.cell_size + self.cell_size // 2
            y2 = grid_offset_y + self.path[i + 1].y * self.cell_size + self.cell_size // 2
            
            painter.drawLine(x1, y1, x2, y2)
    
    def _draw_hover_panel(self, painter: QPainter):
        """Draw skeuomorphic details panel on hover"""
        if self.hovered_room is None or self.hovered_room not in self.rooms:
            return
        
        room = self.rooms[self.hovered_room]
        grid_offset_x = 20
        grid_offset_y = 20
        
        room_x = grid_offset_x + room['x'] * self.cell_size
        room_y = grid_offset_y + room['y'] * self.cell_size
        
        # Position panel above or below room
        panel_width = 140
        panel_height = 70
        panel_x = room_x + self.cell_size // 2 - panel_width // 2
        panel_y = room_y - panel_height - 10 if room_y - panel_height - 10 > 0 else room_y + self.cell_size + 10
        
        # Clamp to widget bounds
        if panel_x < 5:
            panel_x = 5
        if panel_x + panel_width > self.width() - 5:
            panel_x = self.width() - panel_width - 5
        
        # Draw panel background with skeuomorphic effect
        # Outer shadow
        painter.setPen(QPen(QColor(150, 150, 150), 0))
        painter.fillRect(panel_x + 3, panel_y + 3, panel_width, panel_height, QColor(200, 200, 200))
        
        # Main panel background
        painter.setPen(QPen(QColor(80, 80, 80), 2))
        painter.fillRect(panel_x, panel_y, panel_width, panel_height, QColor(245, 245, 250))
        painter.drawRect(panel_x, panel_y, panel_width, panel_height)
        
        # Highlight top-left (embossed effect)
        painter.setPen(QPen(QColor(255, 255, 255), 1))
        painter.drawLine(panel_x + 1, panel_y + 1, panel_x + panel_width - 1, panel_y + 1)
        painter.drawLine(panel_x + 1, panel_y + 1, panel_x + 1, panel_y + panel_height - 1)
        
        # Shadow bottom-right
        painter.setPen(QPen(QColor(120, 120, 120), 1))
        painter.drawLine(panel_x + 1, panel_y + panel_height - 1, panel_x + panel_width - 1, panel_y + panel_height - 1)
        painter.drawLine(panel_x + panel_width - 1, panel_y + 1, panel_x + panel_width - 1, panel_y + panel_height - 1)
        
        # Draw text content
        painter.setPen(QColor(30, 30, 30))
        title_font = QFont()
        title_font.setPointSize(9)
        title_font.setBold(True)
        painter.setFont(title_font)
        painter.drawText(panel_x + 8, panel_y + 8, panel_width - 16, 18,
                        Qt.AlignmentFlag.AlignLeft | Qt.AlignmentFlag.AlignTop,
                        f"Room {self.hovered_room}")
        
        # Draw details
        painter.setPen(QColor(60, 60, 60))
        detail_font = QFont()
        detail_font.setPointSize(7)
        painter.setFont(detail_font)
        
        details = f"Position: ({room['x']}, {room['y']})"
        painter.drawText(panel_x + 8, panel_y + 28, panel_width - 16, 14,
                        Qt.AlignmentFlag.AlignLeft | Qt.AlignmentFlag.AlignTop,
                        details)
        
        status = "Start Point" if self.hovered_room == 1 else "Destination" if self.destination and self.destination.x == room['x'] and self.destination.y == room['y'] else "Available"
        painter.drawText(panel_x + 8, panel_y + 45, panel_width - 16, 14,
                        Qt.AlignmentFlag.AlignLeft | Qt.AlignmentFlag.AlignTop,
                        f"Status: {status}")
    
    def mouseMoveEvent(self, event):
        """Handle mouse move to detect hovering over rooms"""
        grid_offset_x = 20
        grid_offset_y = 20
        
        hovered = None
        for room_id, room in self.rooms.items():
            x = grid_offset_x + room['x'] * self.cell_size
            y = grid_offset_y + room['y'] * self.cell_size
            
            if (x <= event.position().x() <= x + self.cell_size and
                y <= event.position().y() <= y + self.cell_size):
                hovered = room_id
                break
        
        if hovered != self.hovered_room:
            self.hovered_room = hovered
            self.update()
    
    def leaveEvent(self, event):
        """Handle mouse leaving the widget"""
        self.hovered_room = None
        self.update()
    
    def _draw_destination(self, painter: QPainter):
        """Highlight destination room in green with skeuomorphic styling"""
        grid_offset_x = 20
        grid_offset_y = 20
        
        x = grid_offset_x + self.destination.x * self.cell_size
        y = grid_offset_y + self.destination.y * self.cell_size
        
        # Outer shadow
        painter.setPen(QPen(QColor(100, 150, 100), 2))
        painter.fillRect(x + 1, y + 1, self.cell_size - 2, self.cell_size - 2, 
                        QColor(150, 240, 150))
        
        # Inner highlight for 3D effect
        painter.setPen(QPen(QColor(200, 255, 200), 1))
        painter.drawLine(x + 3, y + 3, x + self.cell_size - 3, y + 3)
        painter.drawLine(x + 3, y + 3, x + 3, y + self.cell_size - 3)
        
        # Border
        painter.setPen(QPen(QColor(50, 150, 50), 2))
        painter.drawRect(x + 1, y + 1, self.cell_size - 2, self.cell_size - 2)
