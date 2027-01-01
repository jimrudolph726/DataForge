from PySide6.QtCore import Qt, QRectF, QPointF
from PySide6.QtGui import QColor, QPen, QBrush, QPainter, QPainterPath, QShortcut
from PySide6.QtWidgets import (QWidget, QVBoxLayout, QHBoxLayout, QSpinBox,
    QGraphicsView, QGraphicsScene, QGraphicsRectItem, QPushButton, QLabel, QTableView)
from fixture import WIDTH, HEIGHT


class Node(QGraphicsRectItem):
    def __init__(self, view, i):
        super().__init__(0, 0, WIDTH, HEIGHT)
        self.view, self.i = view, i
        self.lines = []
        self.setPos(*view.lab.graph.points[i])
        flags = QGraphicsRectItem.GraphicsItemFlag
        self.setFlags(flags.ItemIsMovable | flags.ItemSendsGeometryChanges)
        self.setZValue(1)

    def mousePressEvent(self, event):
        self.view.lab.select(self.i + 1)
        super().mousePressEvent(event)

    def itemChange(self, change, value):
        if change == QGraphicsRectItem.GraphicsItemChange.ItemPositionHasChanged:
            self.view.lab.move(self.i, value.x(), value.y())
            for edge in self.lines:
                edge.route()
        return super().itemChange(change, value)

    def paint(self, painter, option, widget=None):
        active = self.view.lab.selected == self.i
        painter.setPen(QPen(QColor("#09796c" if active else "#acbcc6"), 2))
        painter.setBrush(QColor("#e2faf4" if active else "white"))
        painter.drawRoundedRect(self.rect().adjusted(1, 1, -1, -1), 9, 9)
        painter.setPen(QColor("#18334a"))
        painter.drawText(14, 26, self.view.lab.label(self.i))
        painter.drawText(14, 49, "Selected" if active else "Table")


class Edge:
    def __init__(self, view, a, b):
        self.a, self.b = view.nodes[a], view.nodes[b]
        self.item = view.scene().addPath(QPainterPath(), QPen(QColor("#708b99"), 2))
        self.item.setAcceptedMouseButtons(Qt.NoButton)
        self.a.lines.append(self)
        self.b.lines.append(self)
        self.route()

    def route(self):
        start = self.a.pos() + QPointF(WIDTH, HEIGHT/2)
        end = self.b.pos() + QPointF(0, HEIGHT/2)
        path = QPainterPath(start)
        path.cubicTo(start + QPointF(42, 0), end - QPointF(42, 0), end)
        self.item.setPath(path)


class GraphView(QGraphicsView):
    def __init__(self, lab):
        super().__init__()
        self.lab, self.nodes, self.edges = lab, [], []
        self.setScene(QGraphicsScene(self))
        self.setSceneRect(-20000, -20000, 60000, 60000)
        self.setDragMode(QGraphicsView.DragMode.ScrollHandDrag)
        self.setRenderHint(QPainter.Antialiasing)
        self.setBackgroundBrush(QBrush(QColor("#eef3f6")))
        self.setAccessibleName("Graph. Arrows move selection. Shift arrows pan.")
        self.setTransformationAnchor(QGraphicsView.ViewportAnchor.AnchorUnderMouse)
        self.setHorizontalScrollBarPolicy(Qt.ScrollBarAlwaysOff)
        self.setVerticalScrollBarPolicy(Qt.ScrollBarAlwaysOff)
        self.initial = True

    def showEvent(self, event):
        super().showEvent(event)
        if self.initial:
            self.centerOn(self.viewport().width()/2, self.viewport().height()/2)
            self.initial = False

    def refresh(self):
        while len(self.nodes) < self.lab.size:
            node = Node(self, len(self.nodes))
            self.nodes.append(node)
            self.scene().addItem(node)
        for a, b in self.lab.graph.edges[len(self.edges):]:
            self.edges.append(Edge(self, a, b))
        self.viewport().update()

    def zoom(self, factor):
        if 0.25 <= self.transform().m11() * factor <= 3:
            self.scale(factor, factor)

    def wheelEvent(self, event):
        self.zoom(1.1 if event.angleDelta().y() > 0 else 1/1.1)
        event.accept()

    def keyPressEvent(self, event):
        delta = {Qt.Key_Left: (-1, 0), Qt.Key_Right: (1, 0),
                 Qt.Key_Up: (0, -1), Qt.Key_Down: (0, 1)}.get(event.key())
        if delta is None:
            return super().keyPressEvent(event)
        x, y = delta
        if event.modifiers() & Qt.ShiftModifier:
            self.horizontalScrollBar().setValue(self.horizontalScrollBar().value() + x*32)
            self.verticalScrollBar().setValue(self.verticalScrollBar().value() + y*32)
        else:
            self.nodes[self.lab.selected].moveBy(x*8, y*8)


def window(lab):
    root = QWidget()
    root.setWindowTitle("DataForge  /  P-01  ·  Widgets")
    root.resize(1280, 800)
    layout = QVBoxLayout(root)
    bar = QHBoxLayout()
    layout.addLayout(bar)
    graph = GraphView(lab)

    def field(title, value):
        bar.addWidget(QLabel(title))
        box = QSpinBox()
        box.setRange(1, 9999)
        box.setValue(value)
        box.setAccessibleName(title)
        bar.addWidget(box)
        return box

    def button(title, action):
        control = QPushButton(title)
        control.clicked.connect(lambda checked=False: action())
        bar.addWidget(control)

    source = field("Node", 1)
    source.valueChanged.connect(lab.select)
    button("Add", lab.add)
    target = field("Target", 2)
    button("Connect", lambda: lab.link(target.value()))
    minimum = field("Minimum", 100)
    minimum.valueChanged.connect(lab.configure)
    button("−", lambda: graph.zoom(1/1.1))
    button("+", lambda: graph.zoom(1.1))
    button("Run", lambda: lab.run("success"))
    button("Fail", lambda: lab.run("failure"))
    button("Cancel", lab.request)
    info, status = QLabel(), QLabel(lab.status)
    layout.addWidget(info)
    layout.addWidget(graph, 1)
    table = QTableView()
    table.setModel(lab.preview)
    table.setAccessibleName("Synthetic sample")
    table.setFixedHeight(188)
    table.horizontalHeader().setStretchLastSection(True)
    layout.addWidget(table)
    layout.addWidget(status)
    QShortcut("F6", root, activated=graph.setFocus)

    def sync():
        source.setMaximum(lab.size)
        source.setValue(lab.current)
        target.setMaximum(lab.size)
        info.setText(lab.info)
        graph.refresh()

    lab.changed.connect(sync)
    lab.feedback.connect(lambda: status.setText(lab.status))
    sync()
    return root
