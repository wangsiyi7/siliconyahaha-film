from printshop import *


def station():
    d = Page(1800, 730, "fff6d9")
    d.draw(0, 0, 1800, 110, PINE)
    d.txt("RABBIT   HOLE", 80, 82, 71, WHITE, "code", track=4)
    d.txt("AI  EVENTS", 1721, 79, 64, WHITE, "mono", align="r", track=4)
    d.circle(236, 363, 135, RED)
    d.txt("兔", 236, 424, 166, WHITE, "serif", 900, "c")
    d.txt("兔子洞", 899, 467, 293, PINE, "serif", 900, "c", track=40)
    arrow(d, 1440, 367, 263, RED, 34)
    d.draw(0, 570, 1800, 160, "d6451d")
    d.txt("线 下 活 动 库", 900, 682, 86, WHITE, "sans", 800, "c", track=10)
    save(d, "station")
    d = Page(1200, 318, "122a23")
    d.txt("下一站", 78, 203, 125, "fff6de", "sans", 500, track=5)
    d.txt("兔子洞", 1100, 222, 176, "ffe39a", "serif", 900, "r", track=12)
    save(d, "dest")
    d = Page(904, 268, "134635")
    d.txt("线下见", 452, 189, 151, WHITE, "sans", 900, "c", track=35)
    save(d, "meet")
    d = Page(1090, 788, "f7e8c7")
    d.draw(0, 0, 1090, 151, RED)
    d.txt("周末去哪儿？", 544, 111, 88, WHITE, "sans", 800, "c")
    for i, s in enumerate(["分享会", "交流会", "线下聚会"]):
        y = 267 + i * 172
        d.txt(s, 60, y + 44, 86, PINE, "serif", 700)
        arrow(d, 846, y + 6, 156, RED, 18)
        d.ln(60, y + 93, 1020, y + 93, FERN, 4)
    save(d, "schedule")
    d = Page(1260, 360, "d34b21")
    d.txt("SiliconYahaha", 630, 246, 174, WHITE, "italic", align="c")
    save(d, "tramstamp")


station()
