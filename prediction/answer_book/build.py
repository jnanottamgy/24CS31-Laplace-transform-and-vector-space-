#!/usr/bin/env python3
"""Builds prediction/24CS31_Answer_Book.pdf.  Run:  python3 prediction/answer_book/build.py"""
import os, sys, subprocess, importlib
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import core, front
H = []
front.build(H)
for name in ("unit1", "unit2", "unit3", "unit4", "unit5"):
    try: mod = importlib.import_module(name)
    except ModuleNotFoundError: continue
    mod.build(H)
    H.append('</div>')            # close the unit theme wrapper opened by unit_banner
doc = ("<!doctype html><html><head><meta charset='utf-8'><title>24CS31 Answer Book</title>"
       f"<style>{core.CSS}</style></head><body>" + "".join(H) + "</body></html>")
out_html = os.path.join(HERE, "..", "24CS31_Answer_Book.html")
out_pdf  = os.path.join(HERE, "..", "24CS31_Answer_Book.pdf")
open(out_html, "w", encoding="utf-8").write(doc)
chrome = next((p for p in ["/opt/pw-browsers/chromium-1243/chrome-linux64/chrome",
                           "/opt/pw-browsers/chromium-1194/chrome-linux/chrome"] if os.path.exists(p)), None)
if chrome:
    subprocess.run([chrome, "--headless", "--disable-gpu", "--no-sandbox", "--no-pdf-header-footer",
                    "--run-all-compositor-stages-before-draw", "--virtual-time-budget=20000",
                    f"--print-to-pdf={out_pdf}", "file://" + os.path.abspath(out_html)],
                   stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, check=True)
    print("wrote", os.path.relpath(out_pdf))
else:
    print("wrote", os.path.relpath(out_html), "(no chromium found, PDF not rendered)")
