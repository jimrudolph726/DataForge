"""Launch a disposable P-01 surface. Run with --help for options."""
import argparse
import os
from pathlib import Path
from threading import Event, Thread
from time import monotonic

from fixture import Graph, LABELS, rows, stream


def arguments():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("ui", choices=["quick", "widgets"])
    parser.add_argument("--nodes", type=int, choices=[25, 100, 500], default=25)
    parser.add_argument("--rows", type=int, choices=[100, 1000], default=100)
    return parser.parse_args()


if __name__ == "__main__":
    args = arguments()

from PySide6.QtCore import (QObject, QAbstractTableModel, QModelIndex, Qt,
                            Signal, Slot, Property, QUrl)
from PySide6.QtWidgets import QApplication


class Preview(QAbstractTableModel):
    def __init__(self, count):
        super().__init__()
        self.values = rows(count)

    def rowCount(self, parent=QModelIndex()):
        return 0 if parent.isValid() else len(self.values)

    def columnCount(self, parent=QModelIndex()):
        return 0 if parent.isValid() else 3

    def data(self, index, role=Qt.DisplayRole):
        if index.isValid() and role == Qt.DisplayRole:
            return self.values[index.row()][index.column()]

    def headerData(self, section, orientation, role=Qt.DisplayRole):
        if role == Qt.DisplayRole and orientation == Qt.Horizontal:
            return ("Account", "Amount", "Region")[section]


class Harness(QObject):
    changed = Signal()
    topology = Signal()
    feedback = Signal()
    received = Signal(int, str)
    finished = Signal()

    def __init__(self, size, count):
        super().__init__()
        self.graph = Graph(size)
        self.preview = Preview(count)
        self.selected = 0
        self.message = "Select a node, then choose a target"
        self.state = "Ready"
        self.warning = ""
        self.busy = False
        self.cancel = Event()
        self.stop = Event()
        self.received.connect(self.display, Qt.QueuedConnection)
        self.finished.connect(self.done, Qt.QueuedConnection)

    @Property(int, notify=topology)
    def size(self):
        return len(self.graph.points)

    @Property(int, notify=changed)
    def current(self):
        return self.selected + 1

    @Property(str, notify=changed)
    def info(self):
        freshness = "STALE" if self.graph.stale else "Original"
        return (f"{self.message}   |   {freshness} sample · {self.preview.rowCount()} rows"
                f"   |   Filter minimum {self.graph.minimum} · simulation only")

    @Property(str, notify=feedback)
    def status(self):
        return "SIMULATION   |   " + self.state + self.warning

    @Property("QVariantList", notify=topology)
    def links(self):
        return [list(edge) for edge in self.graph.edges]

    @Slot(int, result=str)
    def label(self, i):
        return f"{i+1:03}   {LABELS[i % 5]}"

    @Slot(int, result="QVariantList")
    def point(self, i):
        return list(self.graph.points[i])

    @Slot(int, float, float)
    def move(self, i, x, y):
        self.graph.points[i] = (x, y)

    @Slot(int)
    def select(self, number):
        if 1 <= number <= self.size and self.current != number:
            self.selected = number - 1
            self.message = self.label(self.selected)
            self.changed.emit()

    @Slot()
    def add(self):
        i = self.graph.add()
        x, y = self.graph.points[self.selected]
        self.graph.points[i] = (x + 64, y + 86)
        self.message = f"Added {i + 1} · choose it as target"
        self.topology.emit()
        self.changed.emit()

    @Slot(int)
    def link(self, target):
        self.message = self.graph.connect(self.selected, target - 1)
        if self.message == "Connected":
            self.topology.emit()
        self.changed.emit()

    @Slot(int)
    def configure(self, minimum):
        self.graph.change_filter(minimum)
        self.message = "Filter configured · preview unchanged"
        self.changed.emit()

    @Slot(str)
    def run(self, outcome):
        if self.busy:
            return
        self.busy = True
        self.warning = ""
        self.cancel.clear()
        self.started = monotonic()
        self.state = "Starting"
        self.feedback.emit()

        def produce():
            for seq, event in enumerate(stream(outcome, self.cancel, self.stop)):
                if self.stop.is_set():
                    return
                self.received.emit(seq, event)
            if not self.stop.is_set():
                self.finished.emit()

        self.worker = Thread(target=produce, daemon=True)
        self.worker.start()

    @Slot()
    def request(self):
        if self.busy:
            self.cancel.set()

    @Slot(int, str)
    def display(self, seq, event):
        if event.startswith("Warning"):
            self.warning = "   |   Duplicate ID warning"
        self.state = f"{event}   ·   {monotonic()-self.started:.1f} s"
        self.feedback.emit()
        print(seq, self.status)

    @Slot()
    def done(self):
        self.busy = False

    def shutdown(self):
        self.stop.set()
        if hasattr(self, "worker"):
            self.worker.join()


if __name__ == "__main__":
    app = QApplication([])
    h = Harness(args.nodes, args.rows)
    app.aboutToQuit.connect(h.shutdown)
    if args.ui == "quick":
        if os.name == "nt":
            import PySide6
            # Keep the directory registered while Qt loads QML plugins on demand.
            qt_dll_path = os.add_dll_directory(str(Path(PySide6.__file__).parent))
        from PySide6.QtQml import QQmlApplicationEngine
        engine = QQmlApplicationEngine()
        engine.rootContext().setContextProperty("lab", h)
        engine.rootContext().setContextProperty("sample", h.preview)
        engine.load(QUrl.fromLocalFile(str(Path(__file__).resolve().with_name("CanvasLab.qml"))))
        if not engine.rootObjects():
            raise SystemExit("QML load failed")
    else:
        from widgets import window
        view = window(h)
        view.show()
    result = app.exec()
    if args.ui == "quick":
        # Destroy the bindings before their Python context objects go away.
        del engine
    raise SystemExit(result)
