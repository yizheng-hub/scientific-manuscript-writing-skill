import unittest
import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib import font_manager
from validate_figure_layout import validate_figure_layout, LayoutError


@unittest.skipUnless(
    any(f.name == "Times New Roman" for f in font_manager.fontManager.ttflist),
    "Times New Roman required",
)
class LayoutTests(unittest.TestCase):
    def setUp(self):
        self.rc = plt.rc_context({"axes.prop_cycle": plt.cycler(color=["#42779A", "#C4646C"]), "font.family": "Times New Roman", "font.size": 11})
        self.rc.__enter__()
        self.f, self.ax = plt.subplots(1, 3, figsize=(9, 4))
        self.f.subplots_adjust(bottom=0.4, top=0.8, wspace=0.4)
        self.ps = []
        for i, a in enumerate(self.ax):
            a.plot([0, 1], [0, 1], label="Group")
            a.set_xlabel("Time")
            t = a.set_title(
                f"({'abc'[i]}) Signal", loc="left", size=12, weight="bold", pad=7
            )
            self.ps.append((a, t))

    def test_repeated_curves(self):
        for ax in self.ax:
            ax.plot([0, 1, 2], [1, 2, 3])
        report = validate_figure_layout(self.f, self.ps)
        self.assertIn("Repeated curves", report["redesign_required"][0])

    def test_label_tradeoff(self):
        ax = self.ax[1]
        ax.set_yticks([.2, .8], ["Low (120)", "High (140)"])
        before = validate_figure_layout(self.f, self.ps)
        self.assertTrue(any("b: compare y" in x for x in before["redesign_required"]))
        ax.set_yticklabels(["Low\n(120)", "High\n(140)"])
        after = validate_figure_layout(self.f, self.ps)
        self.assertLess(after["panel_space_pt"]["b"]["y_label_pt"],
                        before["panel_space_pt"]["b"]["y_label_pt"])
        self.assertFalse(any("b: compare y" in x for x in after["redesign_required"]))
        ax.set_yticks([.4, .45], ["Low\n(120)", "High\n(140)"])
        with self.assertRaisesRegex(LayoutError, "overlapping y tick labels"):
            validate_figure_layout(self.f, self.ps)

    def test_peer_alignment_and_primary(self):
        validate_figure_layout(self.f, self.ps, peer_grid=["abc"])
        self.ax[2].set_position(self.ax[2].get_position().translated(0, .02))
        with self.assertRaisesRegex(LayoutError, "Peer alignment"):
            validate_figure_layout(self.f, self.ps, peer_grid=["abc"])
        validate_figure_layout(self.f, self.ps, peer_grid=["ab"], primary="c")

    def test_annotation_on_error_bar(self):
        self.ax[0].errorbar([.25], [.55], yerr=[.35])
        self.ax[0].text(.25, .75, "Sample", ha="center")
        with self.assertRaisesRegex(LayoutError, "annotation overlaps data"):
            validate_figure_layout(self.f, self.ps)

    def test_tick_direction_review(self):
        for ax in self.ax:
            ax.tick_params(direction="in")
        self.ax[1].tick_params(axis="y", direction="out")
        self.ax[2].tick_params(direction="out", length=0)
        report = validate_figure_layout(self.f, self.ps)
        self.assertEqual([s for s in report["review"] if "inward" in s],
                         ["b: check y major ticks against inward default"])

    def test_sparse_and_repeated_bars_require_comparison(self):
        self.ax[0].bar(range(3), [1, 2, 3])
        self.ax[1].barh(range(8), range(8))
        hidden = self.ax[2].bar([0], [1])
        hidden.patches[0].set_visible(False)
        report = validate_figure_layout(self.f, self.ps)
        self.assertEqual(len(report["redesign_required"]), 2)
        self.assertIn("3 visible bars", report["redesign_required"][0])
        self.assertIn("bar panels a, b ", report["redesign_required"][1])
        self.assertTrue(set(report["redesign_required"]).issubset(report["review"]))

    def test_single_large_bar_panel(self):
        self.ax[0].bar(range(7), range(7))
        self.assertEqual(validate_figure_layout(self.f, self.ps)["redesign_required"], [])

    def tearDown(self):
        plt.close(self.f)
        self.rc.__exit__(None, None, None)

    def shared(self, gap, side="bottom"):
        f = self.f
        owners = self.ax[1:].tolist()
        f.canvas.draw()
        boxes = [a.get_tightbbox(f.canvas.get_renderer()) for a in owners]
        x = (boxes[0].x0 + boxes[-1].x1) / 2
        y = min(b.y0 for b in boxes) - gap * f.dpi / 72
        lg = f.legend(
            [owners[0].lines[0]],
            ["Group"],
            loc="upper center",
            bbox_to_anchor=f.transFigure.inverted().transform((x, y)),
            borderaxespad=0,
            frameon=False,
        )
        return {lg: (owners, side)}

    def test_valid_shared(self):
        for dpi in [100, 300]:
            self.f.set_dpi(dpi)
            ls = self.shared(6)
            report = validate_figure_layout(self.f, self.ps, ls)
            self.assertEqual(report["legend_gaps_pt"], [6])
            self.assertFalse(any("intersecting text" in s for s in report["review"]))
            next(iter(ls)).remove()

    def test_external_limits(self):
        for gap in [2, 4, 8, 9, 25]:
            with self.subTest(gap=gap):
                ls = self.shared(gap)
                if gap in (4, 8):
                    validate_figure_layout(self.f, self.ps, ls)
                else:
                    with self.assertRaisesRegex(LayoutError, "gap"):
                        validate_figure_layout(self.f, self.ps, ls)
                next(iter(ls)).remove()

    def test_split(self):
        a, t = self.ps[0]
        t.set_text("Signal")
        for marker in ["a", "(a)"]:
            label = a.text(-0.18, 1.05, marker, transform=a.transAxes)
            with self.assertRaisesRegex(LayoutError, "one Text"):
                validate_figure_layout(self.f, self.ps)
            label.remove()

    def test_header(self):
        for text in [
            "a Signal",
            "(A) Signal",
            "(b) Signal",
            "(a)  Signal",
            "(a)",
            "(a)Signal",
            "(a)\tSignal",
        ]:
            self.ps[0][1].set_text(text)
            with self.assertRaises(LayoutError):
                validate_figure_layout(self.f, self.ps)

    def test_font(self):
        t = self.ps[0][1]
        for attr, value in [
            ("weight", "normal"),
            ("size", 10),
            ("family", "DejaVu Sans"),
        ]:
            with self.subTest(attr=attr):
                t.set(weight="bold", size=12, family="Times New Roman")
                t.set(**{attr: value})
                with self.assertRaisesRegex(LayoutError, "family"):
                    validate_figure_layout(self.f, self.ps)

    def test_missing(self):
        with self.assertRaises(LayoutError):
            validate_figure_layout(self.f, self.ps[:2])
        self.shared(6)
        with self.assertRaisesRegex(LayoutError, "every visible"):
            validate_figure_layout(self.f, self.ps)

    def test_wrong_group(self):
        lg = next(iter(self.shared(6)))
        with self.assertRaisesRegex(LayoutError, "alignment"):
            validate_figure_layout(self.f, self.ps, {lg: ([self.ax[0]], "bottom")})

    def test_inside(self):
        a = self.ax[0]
        for loc in ["upper left", "center"]:
            lg = a.legend(loc=loc, frameon=False)
            spec = {lg: ([a], "inside")}
            if loc == "center":
                with self.assertRaisesRegex(LayoutError, "plotted"):
                    validate_figure_layout(self.f, self.ps, spec)
            else:
                validate_figure_layout(self.f, self.ps, spec)
            lg.remove()

    def test_extra_marker(self):
        self.ax[0].text(-0.14, 1.07, "a", transform=self.ax[0].transAxes)
        with self.assertRaisesRegex(LayoutError, "Detached"):
            validate_figure_layout(self.f, self.ps)

    def test_scatter(self):
        a = self.ax[0]
        a.lines[0].set_visible(False)
        a.scatter([0.5], [0.5], label="Data")
        lg = a.legend(loc="center", frameon=False)
        with self.assertRaisesRegex(LayoutError, "plotted"):
            validate_figure_layout(self.f, self.ps, {lg: ([a], "inside")})

    def test_local(self):
        a = self.ax[0]
        self.f.canvas.draw()
        bb = a.get_tightbbox(self.f.canvas.get_renderer())
        xy = a.transAxes.inverted().transform(
            ((bb.x0 + bb.x1) / 2, bb.y0 - 6 * self.f.dpi / 72)
        )
        lg = a.legend(
            loc="upper center", bbox_to_anchor=xy, borderaxespad=0, frameon=False
        )
        self.assertEqual(
            validate_figure_layout(self.f, self.ps, {lg: ([a], "bottom")})[
                "legend_gaps_pt"
            ],
            [6],
        )

    def test_frame(self):
        ls = self.shared(6)
        next(iter(ls)).set_frame_on(True)
        with self.assertRaisesRegex(LayoutError, "frame"):
            validate_figure_layout(self.f, self.ps, ls)


if __name__ == "__main__":
    unittest.main()
