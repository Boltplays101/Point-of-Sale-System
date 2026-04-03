import sys
from PyQt6.QtCore import Qt, QAbstractTableModel
from PyQt6.QtWidgets import *
from pos.controller import Controller

class SearchSales(QWidget):
    def __init__(self, menu):
        super().__init__()
        self.menu = menu
        self.controller:Controller = menu.dashboard.main_menu.controller
        
        self.setWindowTitle("Sale Line")
        self.setFixedSize(900, 400)
        
        layout = QHBoxLayout
        layout.setAlignment(Qt.AlignmentFlag.AlignCenter)
        
        sales_table = SaleTable
        
    def buildTableArray() -> list[list]:
        
        pass
        
'''-------------------------------------------------------------------------'''

class SaleTable(QAbstractTableModel):
    def __init__(self, data):
        super().__init__()
        self._data = data
        
    def data(self, index, role):
        if role == Qt.ItemDataRole.DisplayRole: return self._data[index.row()][index.column()]
    
    def rowCount(self, index):
        return len(self._data)
    
    def columnCount(self, index):
        return len(self._data[0])