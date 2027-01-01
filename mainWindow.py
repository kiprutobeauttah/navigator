from PyQt6.QtWidgets import (QMainWindow, QWidget, QVBoxLayout, QHBoxLayout, 
                             QLineEdit, QPushButton, QLabel, QComboBox)
from PyQt6.QtCore import Qt
from navigatorWidget import NavigatorWidget
from pathFinder import PathFinder, Point

class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Room Navigator")
        self.setGeometry(100, 100, 1000, 700)
        
        # Create pathfinder (10x5 grid for 50 rooms)
        self.pathfinder = PathFinder(10, 5)
        self.navigator = NavigatorWidget(10, 5, 60)
        
        # Setup UI
        self._setup_ui()
    
    def _setup_ui(self):
        """Setup the main UI"""
        central_widget = QWidget()
        self.setCentralWidget(central_widget)
        
        main_layout = QVBoxLayout()
        
        # Search bar layout
        search_layout = QHBoxLayout()
        
        search_label = QLabel("Go to Room:")
        self.room_combo = QComboBox()
        self.room_combo.addItem("Select a room...")
        for room_id in range(1, 51):
            self.room_combo.addItem(f"Room {room_id}")
        
        search_btn = QPushButton("Navigate")
        search_btn.clicked.connect(self._on_navigate)
        
        clear_btn = QPushButton("Clear")
        clear_btn.clicked.connect(self._on_clear)
        
        search_layout.addWidget(search_label)
        search_layout.addWidget(self.room_combo)
        search_layout.addWidget(search_btn)
        search_layout.addWidget(clear_btn)
        search_layout.addStretch()
        
        # Info label
        self.info_label = QLabel("Select a room to navigate")
        
        # Add to main layout
        main_layout.addLayout(search_layout)
        main_layout.addWidget(self.info_label)
        main_layout.addWidget(self.navigator)
        
        central_widget.setLayout(main_layout)
    
    def _on_navigate(self):
        """Handle navigation request"""
        selected = self.room_combo.currentText()
        
        if selected == "Select a room...":
            self.info_label.setText("Please select a room")
            return
        
        # Extract room number
        room_num = int(selected.split()[1])
        
        # Get start and destination rooms
        start_room = self.navigator.rooms[1]
        dest_room = self.navigator.rooms[room_num]
        
        start_point = Point(start_room['x'], start_room['y'])
        dest_point = Point(dest_room['x'], dest_room['y'])
        
        # Find path
        path = self.pathfinder.find_path(start_point, dest_point)
        
        if path:
            self.navigator.set_path(path)
            self.navigator.set_destination(dest_point)
            path_str = ' → '.join([
                f"R{self.navigator.rooms[1]['x']}" if p == start_point 
                else f"R{dest_room['x']}" 
                for p in path
            ])
            self.info_label.setText(
                f"Route to {selected}: {len(path) - 1} steps | Path: {path_str}"
            )
        else:
            self.info_label.setText(f"No route found to {selected}")
    
    def _on_clear(self):
        """Clear the current route"""
        self.navigator.set_path([])
        self.navigator.set_destination(None)
        self.room_combo.setCurrentIndex(0)
        self.info_label.setText("Route cleared")
