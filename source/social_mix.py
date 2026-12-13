"""Music edit for the 9:16 cut. Preserve the transients, place them on the new cuts."""

from mix import *
from foley import a as moments, air, page, stamp, bell, button, ring, pop, lens, click


def place(target, src, dest, start, length, cross=0.044, amp=1):
    # Blend before the cut so that each destination starts with its original downbeat.
    lo = n(start)
    left = n(dest)
    length = n(length)
    before = min(n(cross), lo, left)
    if before:
        m = np.linspace(0, np.pi * 0.5, before)[:, None].astype("float32")
        target[left - before : left] *= np.cos(m)
        target[left - before : left] += src[lo - before : lo] * np.sin(m) * amp
    target[left : left + length] = src[lo : lo + length] * amp


def effect(src, dest, start, dur, amp=1.0):
    y = src[n(start) : n(start + dur)].copy()
    f = np.ones(len(y), dtype="float32")
    fade(f, 0.017, 0.038)
    add(moments, dest, y * f[:, None], amp)


def compose():
    m = read("music")
    bed = audio(30)
    place(bed, m, 0, 0, 4)
    place(bed, m, 4, 8, 20)
    place(bed, m, 24, 58, 2, 0.118)
    place(bed, m, 26, 68, 4, 0.13)
    original = read("effects")
    effect(original, 0.0, 0.14, 1.814, 0.85)
    page(1.766, 0.097, -0.641, 0.416)
    click(3.315, 0.124, 0.21)
    pop(3.41, 421, 0.075, 0.19)
    bell(3.513, 76, 0.051, -0.176)
    air(3.694, 0.44, 0.106, 0.518)
    effect(original, 3.923, 9.876, 3.832, 0.78)
    stamp(5.799, 0.114, -0.17)
    page(7.761, 0.12, 0.536, 0.431)
    bell(8.068, 78, 0.053, -0.24)
    bell(8.217, 81, 0.044, -0.12)
    for k in range(4):
        pop(8.428 + k * 0.149, 315 + k * 61, 0.032, -0.316 + 0.16 * k)
    air(9.686, 0.511, 0.11, -0.519)
    button(10.856, 0.184)
    button(11.396, 0.138)
    page(11.721, 0.102, -0.364, 0.48)
    ring(12.207, 0.059, 0.29)
    effect(original, 13.076, 32.329, 0.326, 1.186)
    air(13.718, 0.421, 0.081, 0.613)
    page(14.171, 0.134, -0.45, 0.432)
    page(14.818, 0.151, 0.32, 0.443)
    stamp(15.236, 0.107, 0.152)
    for j in range(3):
        pop(16.102 + j * 0.145, 307 + j * 95, 0.059, 0.22 - 0.24 * j)
    click(17.031, 0.09, -0.14)
    page(17.674, 0.118, 0.397, 0.501)
    for k in range(2):
        page(18.403 + k * 0.556, 0.142, 0.315, 0.433)
    air(19.743, 0.473, 0.113, 0.531)
    pop(20.189, 438, 0.074)
    for j, k in enumerate([81, 83, 86]):
        bell(20.641 + 0.103 * j, k, 0.041, -0.366 + 0.271 * j)
    page(21.764, 0.147, 0.406, 0.449)
    stamp(22.282, 0.083, -0.215)
    effect(original, 22.811, 57.029, 3.493, 0.861)
    lens(23.949, 0.157, 0.168)
    page(25.757, 0.137, 0.432, 0.421)
    stamp(26.228, 0.127, 0.105)
    bell(27.481, 81, 0.045, -0.311)
    bell(27.752, 86, 0.036, 0.123)
    air(29.07, 0.311, 0.04, 0.208)
    s = moments[: n(30)]
    write("social-effects", s)
    print(master("social", bed * (0.098 / rms(bed)) + s * (0.026 / rms(s)), -15.87))


if __name__ == "__main__":
    compose()
