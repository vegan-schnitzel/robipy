"""
Collection of matplotlib styles for different contexts.
"""

import matplotlib
import seaborn as sns
from matplotlib.backends.backend_pgf import FigureCanvasPgf

# figure sizes for my MSc "thesis" layout
PT_PER_INCH = 72.27  # TeX points, NOT 72
TEXTWIDTH = 388.85 / PT_PER_INCH
PAGECENTER = 439.44 / PT_PER_INCH
PAPERWIDTH = 597.51 / PT_PER_INCH
TEXTHEIGHT = 570.25 / PT_PER_INCH
CM = 1/2.54  # centimeters in inches

STYLES = {
    "general": {
        "seaborn_style": "ticks",
        "rcParams": {
            "savefig.dpi": 400,
            "axes.titlesize": "medium",
            "font.size": 10,
            "font.family": "sans-serif",
            "font.sans-serif": ["Fira Sans", "DejaVu Sans"],
            "mathtext.fontset": "stixsans",
            "xtick.color": "0.8",
            "ytick.color": "0.8",
            "axes.edgecolor": "0.8",
            "text.color": "black",
            "axes.labelcolor": "black",
            "xtick.labelcolor": "black",
            "ytick.labelcolor": "black",
            "pgf.rcfonts": False,  # don't setup fonts from rc parameters
            "pgf.texsystem": "lualatex",
            "pgf.preamble": r"""\usepackage{unicode-math}
                                \setmainfont{Fira Sans}
                                \setsansfont{Fira Sans}
                                \setmathfont{Fira Math}"""
        },
    },
    "paper": {
        "seaborn_style": "ticks",
        "rcParams": {
            "savefig.dpi": 600,
            "font.size": 10,
            "axes.titlesize": "medium",
            "font.family": "sans-serif",
            "font.sans-serif": ["Fira Sans"],  # TeX Gyre Heros (use unicode symbols)
            "mathtext.fontset": "stixsans",
            "grid.linewidth": 0.8,
            "xtick.major.width": 0.8,
            "ytick.major.width": 0.8,
            "hatch.linewidth": 0.4,  # sometimes ignored
            "grid.color": "0.8",
            "xtick.color": "0.2",
            "ytick.color": "0.2",
            "axes.edgecolor": "0.2",
            "hatch.color": "0.2",
            "text.color": "black",
            "axes.labelcolor": "black",
            "xtick.labelcolor": "black",
            "ytick.labelcolor": "black",
            "pgf.rcfonts": False,  # don't setup fonts from rc parameters
            "pgf.texsystem": "lualatex",
            "pgf.preamble": r"""\usepackage{unicode-math}
                                \setmainfont{Fira Sans}
                                \setsansfont{Fira Sans}
                                \setmathfont{Fira Math}"""
        },
    },
    "thesis": {
        "seaborn_style": "ticks",
        "rcParams": {
            "savefig.dpi": 400,
            "font.size": 10.95,
            "axes.titlesize": "medium",
            "font.family": ["Fira Sans", "Inter", "DejaVu Sans"],
            "mathtext.fontset": "stixsans",    # doesn't support arbitrary OpenType math fonts
            "xtick.color": "0.8",
            "ytick.color": "0.8",
            "axes.edgecolor": "0.8",
            "text.color": "black",  # "black" finally worked, yay
            "axes.labelcolor": "black",
            "xtick.labelcolor": "black",
            "ytick.labelcolor": "black",
            "pgf.rcfonts": False,  # don't setup fonts from rc parameters
            "pgf.texsystem": "lualatex",
            "pgf.preamble": r"""\usepackage{unicode-math}
                                \setmainfont{Fira Sans}[Scale=0.9127110321847455, BoldFont={Fira Sans SemiBold}]
                                \setmathfont{Fira Math}[Scale=0.9127110321847455]"""
                                # \setmainfont{Luciole}
                                # \setmathfont{Luciole Math}"""
        },
    },
    "präsi": {
        "seaborn_style": "white",
        "rcParams": {
            "savefig.dpi": 400,
            "font.size": 11,  # size of axes labels, not tick labels (they're smaller)
            "font.family": ["Fira Sans", "Inter", "DejaVu Sans"],
            "mathtext.fontset": "stixsans",    # doesn't support arbitrary OpenType math fonts
            "text.color": "black",  # "black" finally worked, yay
            "axes.labelcolor": "black",
            "xtick.labelcolor": "black",
            "ytick.labelcolor": "black",
            "pgf.rcfonts": False,  # don't setup fonts from rc parameters
            "pgf.texsystem": "lualatex",
            "pgf.preamble": r"""\usepackage{unicode-math}
                                \setmainfont{Fira Sans}
                                \setmathfont{Fira Math}"""
        },
    },
}


def add_grid(ax):
    """
    Enable grid and remove now redundant ticks. For "thesis" style.
    """
    ax.grid(True)
    ax.tick_params(which='both', left=False, bottom=False)


def apply_style(style_name="general"):
    """
    Apply a predefined matplotlib style.
    """
    style = STYLES[style_name]
    sns.set_theme(
        style=style["seaborn_style"],
        rc=style["rcParams"],
        context=None,  # important! otherwise seaborn hardcodes some font sizes
        palette="deep",
        color_codes=True
    )
    # registering "pgf" backend for handling pdf output
    matplotlib.backend_bases.register_backend('pdf', FigureCanvasPgf)
