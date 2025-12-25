APP_QSS = """
* { font-family: 'Segoe UI'; font-size: 15px; }
QMainWindow { background: #ffffff; }
QPushButton { border-radius: 10px; padding: 8px 18px; }
QPushButton#Primary { background: #2f80ff; color: white; }
QPushButton#Secondary { background: #f2f2f2; color: #111; }
QPushButton#TabButton { background: transparent; color: #777; font-weight: 600; }
QPushButton#TabButton[active="true"] { background: #2f80ff; color: white; }
QWidget#TimeCell { background: #cccccc; border-radius: 12px; }
QWidget#TimeCell QLabel { color: black; }
QWidget#TimeCell[busy="true"] { background: #ffb3b3; }
QWidget#TimeCell[partial_busy="true"] { background: #fff28a; }
QWidget#TimeCell[selected="true"] { background: #fff28a; }
QHeaderView::section { font-weight: 600; padding: 12px; }
"""