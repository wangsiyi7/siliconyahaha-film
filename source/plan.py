"""Plates conform to 24fps. Square negative space allows alternate layouts."""

import json, hashlib, sys, subprocess, zipfile
from paths import *


def clip(name, n, samp, w=1920, h=1080, alpha=False):
    return dict(name=name, frames=n, w=w, h=h, alpha=alpha, samples=samp)


plan = [
    clip("workbench", 96, 40),
    clip("station", 144, 36),
    clip("coast", 192, 40),
    clip("reader", 144, 32, alpha=True),
    clip("switch", 96, 32, 1360, 1360, True),
    clip("soda", 96, 32, 1360, 1360, True),
    clip("reports", 96, 36, 1360, 1360, True),
    clip("calendar", 72, 30, 1672, 1672, True),
    clip("smile-orbit", 96, 30, 1280, 1280, True),
    clip("loop", 144, 38, 1440, 1440, True),
]
