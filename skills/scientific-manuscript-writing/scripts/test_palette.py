import unittest
import matplotlib.pyplot as plt
from figure_palette import check_palette, swatches
from paired_evidence import linked_views

class PaletteTests(unittest.TestCase):
    def test_marks(self):
        colours = swatches()
        self.assertEqual(len(set(colours)), 44)
        fig, ax = plt.subplots()
        self.addCleanup(plt.close, fig)
        ax.fill_between([0, 1], [1, 2], color=colours[1])
        ax.plot([0, 1], color=colours[0])
        check_palette(fig)
        bars = ax.bar([0], [1], color="#C95A29")
        with self.assertRaisesRegex(ValueError, "C95A29"):
            check_palette(fig)
        bars.remove()
        ax.scatter([1], [1], color="#17628A")
        with self.assertRaisesRegex(ValueError, "17628A"):
            check_palette(fig)

    def test_linked(self):
        data = linked_views([[1, 3], [-3, 1]], [[3, 4], [6, 8]], ["i", "j"])
        self.assertEqual(data["paired"]["j"].tolist(), [[1,8],[3,4]])
        self.assertEqual(data["daily"].tolist(), [[-1,7],[2,3.5]])
        self.assertEqual(data["profiles"].tolist(), [[-1,2],[4.5,6]])

    def test_density(self):
        from figure_palette import allow_density
        fig, ax = plt.subplots()
        self.addCleanup(plt.close, fig)
        line, = ax.plot([1,2], color="#42779A", alpha=.25)
        with self.assertRaisesRegex(ValueError, "translucent"):
            check_palette(fig)
        allow_density(line, "individual trajectories")
        check_palette(fig)
        ax.fill_between([0,1], [1,2], color="#9EC0B3", alpha=.6)
        with self.assertRaisesRegex(ValueError, "translucent"):
            check_palette(fig)

    def test_mixed_render(self):
        import tempfile
        from pathlib import Path
        from PIL import Image
        from figure_palette import check_render
        with tempfile.TemporaryDirectory() as d:
            p = Path(d)/"marks.png"
            im = Image.new("RGB", (60,30), "#42779A")
            im.save(p)
            check_render(p)
            im.paste("#C4D9D1", (0,0,30,30))
            im.save(p)
            with self.assertRaisesRegex(ValueError, "C4D9D1"):
                check_render(p)
