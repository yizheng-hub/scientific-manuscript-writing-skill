"""Paired longitudinal evidence for prose and linked figures. Requires NumPy."""
import numpy as np


def contrasts(change, groups):
    """Rows are matched units, columns equally weighted observations, positive is a cost."""
    x = np.asarray(change, dtype=float)
    g = np.asarray(groups)
    if x.ndim != 2 or g.shape != (x.shape[1],) or not x.size or not np.isfinite(x).all():
        raise ValueError("Require a complete finite unit by occasion matrix and one group per occasion")
    out = {}
    for name in dict.fromkeys(g.tolist()):
        part = x[:, g == name]
        unit = part.mean(axis=1)
        out[name] = dict(mean=float(part.mean()), total=float(part.sum()), pairs=part.size,
                         units_up=int(sum(unit > 0)), units_down=int(sum(unit < 0)),
                         pairs_up=int((part > 0).sum()), pairs_down=int((part < 0).sum()),
                         contribution=float(part.sum()/x.size))
    if not np.isclose(sum(v["contribution"] for v in out.values()), x.mean()):
        raise ValueError("Group partition does not reconcile")
    return out


def composition(primary, cost):
    """Four exclusive shares by occasion. Group ties with no reduction."""
    x, y = np.asarray(primary), np.asarray(cost)
    if x.shape != y.shape or x.ndim != 2 or not np.isfinite([x,y]).all():
        raise ValueError("Mismatched or nonfinite paired changes")
    state = 2*(x >= 0).astype(int) + (y > 0)
    return np.array([(state == i).mean(axis=0)*100 for i in range(4)])


def trajectories(ax, t, series, colour):
    """Reference 17. Draw real unit paths behind a mean and interquartile interval."""
    from figure_palette import groups
    light = next(v[-1] for v in groups().values() if colour == v[0])
    ax.fill_between(t, *np.percentile(series,[25,75],axis=0), color=light, lw=0)
    ax.plot(t, series.T, color=groups()["G06"][-1], lw=.38)
    ax.plot(t, series.mean(axis=0), color=colour, lw=1.65, marker="o", ms=3)
    ax.axhline(0, color="black", lw=.65, ls=":")


def strip(ax, t, shares, colours):
    """Reference 9. Align with the time plot above. Use equal observation spacing."""
    bottom = np.zeros(len(t))
    if len(shares) != len(colours) or not np.allclose(shares.sum(axis=0),100):
        raise ValueError("Check shares and colour mapping")
    for row, colour in zip(shares, colours):
        ax.bar(t, row, width=.91, bottom=bottom, color=colour, edgecolor="white", linewidth=.35)
        bottom += row
    ax.set(ylim=(0,100),yticks=[0,50,100],xlim=(min(t)-.5,max(t)+.5))


def linked_views(primary, cost, groups):
    """Keep both magnitudes paired across all views, in one stable unit order."""
    x, y = (np.asarray(a, dtype=float) for a in (primary, cost))
    shares = composition(x, y)
    contrasts(x, groups)
    g = np.asarray(groups)
    order = np.argsort(x.mean(axis=1), kind="stable")
    paired = {key: np.column_stack([a[:, g == key].mean(axis=1) for a in (x,y)])[order]
              for key in dict.fromkeys(g.tolist())}
    return dict(order=order, paired=paired, shares=shares,
                profiles=np.stack([x.mean(axis=0), y.mean(axis=0)]),
                daily=np.column_stack([x.mean(axis=1), y.mean(axis=1)])[order])
