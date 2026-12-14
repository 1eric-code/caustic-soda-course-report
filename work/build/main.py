# -*- coding: utf-8 -*-
import os, sys, traceback
sys.path.insert(0, "work/build")

g = {"__name__": "__main__", "__file__": "work/build/main.py"}
parts = ["part1.py", "part2.py", "part3.py", "part4.py"]
for name in parts:
    path = os.path.join("work/build", name)
    try:
        exec(compile(open(path, encoding="utf-8").read(), path, "exec"), g)
        print("ok", name)
    except Exception:
        traceback.print_exc()
        raise

prs = g["prs"]
prs.core_properties.title = "从缺陷活性中心到细胞器精准组装：纳米酶肿瘤治疗研究进展"
prs.core_properties.author = "程筑"
prs.core_properties.subject = "专业英语课程文献检索与阅读汇报"
prs.save(g["OUT"])
print("saved", g["OUT"], "slides:", len(prs.slides))
