import unittest
from threading import Event

from fixture import Graph, rows, stream


class FixtureTests(unittest.TestCase):
    def test_all_sizes(self):
        for size in (25, 100, 500):
            with self.subTest(size=size):
                graph = Graph(size)
                self.assertEqual(len(graph.points), size)
                self.assertEqual(len(graph.edges), size-1)
                self.assertTrue(all(a < b for a, b in graph.edges))
                graph.points[0] = (41, 39)
                self.assertFalse(graph.stale)
                added = graph.add()
                self.assertEqual(graph.connect(0, added), "Connected")
                previous = graph.edges.copy()
                for a, b, reason in [(added, 0, "Cycle rejected"), (0, 0, "Cycle rejected"),
                                     (0, added, "Already connected"), (-1, 0, "Unknown node")]:
                    self.assertEqual(graph.connect(a, b), reason)
                    self.assertEqual(graph.edges, previous)
                self.assertEqual(graph.connect(added, 1), "Connected")
                self.assertEqual(graph.connect(size-1, 0), "Cycle rejected")

    def test_filter(self):
        graph = Graph(25)
        graph.change_filter(100)
        self.assertFalse(graph.stale)
        graph.change_filter(101)
        self.assertTrue(graph.stale)

    def test_preview(self):
        for n in (100, 1000):
            sample = rows(n)
            self.assertEqual(len(sample), n)
            self.assertEqual(sample[0], ("000001", "1.23", "West"))
            self.assertEqual(sample[6][1], "NULL")
            self.assertEqual(sample[9][1], "12.30")

    def test_endings(self):
        for outcome, terminal in [("success", "Succeeded"), ("failure", "Failed")]:
            events = list(stream(outcome, Event(), Event(), 0))
            self.assertEqual(len(events), 601)
            self.assertEqual(events[99], "Reading 100 / 100")
            self.assertEqual(events[100], "Waiting · total unknown")
            self.assertEqual(events[200], "Warning · duplicate ID")
            self.assertTrue(events[-1].startswith(terminal))
            self.assertFalse(any(s.startswith(("Succeeded", "Failed")) for s in events[:-1]))

    def test_cancel_during_wait(self):
        cancel = Event()
        events = stream("success", cancel, Event(), 0)
        for _ in range(101):
            event = next(events)
        self.assertTrue(event.startswith("Waiting"))
        cancel.set()
        self.assertEqual(list(events), ["Cancel requested", "Cancelled"])

    def test_shutdown(self):
        stop = Event()
        stop.set()
        self.assertEqual(list(stream("success", Event(), stop, 0)), [])


if __name__ == "__main__":
    unittest.main()
