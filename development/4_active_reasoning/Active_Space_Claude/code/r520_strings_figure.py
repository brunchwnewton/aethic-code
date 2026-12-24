#!/usr/bin/env python3
"""r520 -- the two ways in which the matter of a disk acts in the law of galaxies (Paper III, Figure "strings"; December 24, 2026).

As events the stars are points. As rays each star is spread evenly along its phase circle. In the gnomonic image, with the disk in the
plane Z = 0, the circle through the star at R e^(i phi) is the straight line R e^(i phi) (1 + i Z/l) (Paper III, Proposition on the
rays off the plane): the lines through one ring of stars rule a hyperboloid, and the line through the center is the axis.

Usage:  python r520_strings_figure.py --figures DIR        (NumPy and Matplotlib)
"""
import argparse
import os

import numpy as np

TEAL, PURPLE, BRICK, INK, MUTED, GRID = '#1b7f79', '#6a4c93', '#b5483a', '#22313f', '#7a8793', '#cfd6dc'
RINGS = ((0.0, 1, 0.0), (0.40, 5, 0.35), (0.86, 10, 0.05))                             # radius over the leaf's, stars, first angle
TILT = np.radians(24.0)                                                                # the eye above the plane of the disk
TOP = 1.05                                                                             # how far up and down the lines are drawn


def screen(X, Y, Z):
    """Picture coordinates and depth (positive toward the eye) of a point of the image."""
    return X, Y * np.sin(TILT) + Z * np.cos(TILT), -Y * np.cos(TILT) + Z * np.sin(TILT)


def stars():
    for R, n, a in RINGS:
        for k in range(n):
            yield R * np.exp(1j * (a + 2 * np.pi * k / n))


def disk(ax):
    q = np.linspace(0, 2 * np.pi, 300)
    x, y, _ = screen(1.05 * np.cos(q), 1.05 * np.sin(q), 0 * q)
    ax.fill(x, y, color='#eef2f4', lw=0, zorder=0)
    ax.plot(x, y, color=GRID, lw=0.8, zorder=0)


def points(ax):
    disk(ax)
    for w in stars():
        x, y, d = screen(w.real, w.imag, 0.0)
        ax.plot([x], [y], 'o', ms=4.2, color=BRICK, mec='white', mew=0.4, zorder=5 + d)


def strings(ax):
    disk(ax)
    for w in stars():
        z = np.linspace(-TOP, TOP, 2)
        p = w * (1 + 1j * z)
        x, y, d = screen(p.real, p.imag, z)
        front = (d.mean() + 1.0) / 2.0                                                 # nearer strings are drawn stronger
        ax.plot(x, y, color=PURPLE, lw=0.7 + 0.7 * front, alpha=0.30 + 0.55 * front, zorder=3 + d.mean(), solid_capstyle='round')
        x, y, d = screen(w.real, w.imag, 0.0)
        ax.plot([x], [y], 'o', ms=3.4, color=PURPLE, mec='white', mew=0.3, zorder=6 + d)


def dress(ax, title, note, size):
    ax.set_xlim(-1.62, 1.62)
    ax.set_ylim(-1.95, 1.56)
    ax.set_aspect('equal')
    ax.axis('off')
    ax.set_title(title, loc='center')
    ax.text(0, -1.62, note, ha='center', va='top', color=INK, fontsize=size)


def paper(path):
    import matplotlib.pyplot as plt
    fig, (a, b) = plt.subplots(1, 2, figsize=(5.4, 2.75))
    points(a)
    strings(b)
    dress(a, 'As events: points', 'The pull falls as $1/R^2$.', 8)
    dress(b, 'As rays: strings', 'The pull falls as $1/R$.', 8)
    fig.subplots_adjust(left=0.01, right=0.99, bottom=0.02, top=0.91, wspace=0.02)
    fig.savefig(path)
    return fig


if __name__ == '__main__':
    ap = argparse.ArgumentParser(description=__doc__.split('\n')[0])
    ap.add_argument('--figures', required=True)
    a_ = ap.parse_args()
    import matplotlib
    matplotlib.use('Agg')
    import matplotlib.pyplot as plt
    plt.rcParams.update({'font.size': 8, 'axes.titlesize': 9, 'savefig.dpi': 400, 'mathtext.fontset': 'dejavusans'})
    paper(os.path.join(a_.figures, 'fig_strings.png'))
