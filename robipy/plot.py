"""
Everything related to creating figures.
"""

import calendar

import cartopy.crs as ccrs
import matplotlib as mpl
import numpy as np


def circular_stereo(ax):
    """
    Compute a circle in axes coordinates, which we can use as a boundary
    for the map. We can pan/zoom as much as we like - the boundary will be
    permanently circular.
    Based on: https://scitools.org.uk/cartopy/docs/v0.15/examples/always_circular_stereo.html
    """
    theta = np.linspace(0, 2*np.pi, 100)
    center, radius = [0.5, 0.5], 0.5
    verts = np.vstack([np.sin(theta), np.cos(theta)]).T
    circle = mpl.path.Path(verts * radius + center)

    ax.set_boundary(circle, transform=ax.transAxes)


def coastlines(ax, **kwargs):
    """
    Add coastlines with decent default options to cartopy plot.
    """
    opts = {"resolution": "110m", "lw": 0.7, "alpha": 0.4}
    opts.update(kwargs)
    return ax.coastlines(**opts)


# better version: returns the gridliner so it can also be tweaked later!
def gridlines(ax, **kwargs):
    """
    Add gridlines with decent default options to a cartopy plot.
    """
    opts = {"lw": 0.4, "alpha": 0.3, "color": "k", "linestyle": "--"}
    opts.update(kwargs)
    return ax.gridlines(**opts)


def bgx_box(ax, res=50):
    """
    Draw BGx bounding box from Athanase et al.
    (adding points to increase resolution)
    """
    ax.plot(
        np.append(np.linspace(140, 230, res), [230, 140, 140]),
        np.append(np.repeat(73, res), [90, 90, 73]),
        marker=None, c='k', lw=1, alpha=0.9, transform=ccrs.PlateCarree()
    )


def bhx_box(ax, **kwargs):
    """
    Draw BHx bounding box from serreze2011 ("characteristics of BH" paper)
    """
    opts = {"lw": 0.8, "ls": "--", "color": "k", "alpha": 0.9}
    opts.update(kwargs)
    return ax.plot(
        np.hstack((np.linspace(180, 225, 50), np.linspace(225, 180, 50), 180)).ravel(),
        np.hstack((np.repeat(72.5, 50), np.repeat(80, 50), 72.5)).ravel(),
        marker=None, transform=ccrs.PlateCarree(), **opts
    )


def draw_bbox(ax, lon1, lon2, lat1, lat2, color="r"):
    """
    Draw bounding box using (more or less) cdo's `sellonlatbox` syntax
    """
    ax.plot(
        np.hstack((np.linspace(lon1, lon2, 50), np.linspace(lon2, lon1, 50), lon1)),
        np.hstack((np.repeat(lat1, 50), np.repeat(lat2, 50), lat1)),
        marker=None, c=color, lw=0.85, transform=ccrs.PlateCarree()
    )


def months_as_letter(ax):
    """
    Translates integer month values to single-letter abbreviation.

    Parameters
    ----------
    ax : matplotlib.axes
    """
    formatter = mpl.ticker.FuncFormatter(
        # why +1 though?
        lambda x, pos: calendar.month_abbr[x+1][0]
    )
    ax.xaxis.set_major_formatter(formatter)


class MidpointNormalize(mpl.colors.Normalize):
    """
    Choose data range while preserving midpoint in divergent colorbars.
    Caution: Should be used together with ClippedAutoLocator or MidpointAutoLocator
             to avoid inconsistent colorbar tick labels!

    Creates a subclass of mpl.colors.Normalize based on:
    https://stackoverflow.com/a/50003503
    """
    def __init__(self, midpoint=0, **kwargs):
        super().__init__(**kwargs)
        self.midpoint = midpoint

    def __call__(self, value):
        nmin, nmid, nmax = self._normalized_bounds()
        x, y = [self.vmin, self.midpoint, self.vmax], [nmin, nmid, nmax]
        return np.ma.masked_array(np.interp(value, x, y))

    def _normalized_bounds(self):
        nmin = max(0, 1 / 2 * (1 - abs((self.midpoint - self.vmin) / (self.midpoint - self.vmax))))
        nmax = min(1, 1 / 2 * (1 + abs((self.vmax - self.midpoint) / (self.midpoint - self.vmin))))
        return nmin, 0.5, nmax


class ClippedAutoLocator(mpl.ticker.MaxNLocator):
    """
    Subclass of mpl.ticker.MaxNLocator that strictly clips ticks to [vmin, vmax].
    """
    def __init__(self, nbins='auto', steps=[1, 2, 2.5, 5, 10], include_ends=False):
        super().__init__(nbins=nbins, steps=steps)
        self.include_ends = include_ends

    def tick_values(self, vmin, vmax):
        ticks = super().tick_values(vmin, vmax)
        ticks = ticks[(ticks >= vmin) & (ticks <= vmax)]
        if self.include_ends:
            ticks = np.concatenate([[vmin, vmax], ticks])
        return ticks


class EndRoundingFormatter(mpl.ticker.ScalarFormatter):
    """
    ScalarFormatter that formats the ticks at vmin/vmax with a fixed number
    of decimals; all inner ticks get different fixed number of decimals.
    """
    def __init__(self, inner_decimals=0, end_decimals=2, **kwargs):
        super().__init__(**kwargs)
        self.inner_decimals = inner_decimals
        self.end_decimals = end_decimals

    def __call__(self, x, pos=None):
        vmin, vmax = self.axis.get_view_interval()
        if np.isclose(x, vmin) or np.isclose(x, vmax):
            return f"{x:.{self.end_decimals}f}"
        return f"{x:.{self.inner_decimals}f}"