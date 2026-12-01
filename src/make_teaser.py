"""Teaser print + AR tracking image. Usage: python make_teaser.py [url]"""
import sys, os
from art import teaser

out = os.path.join(os.path.dirname(__file__), "..", "assets")
url = sys.argv[1] if len(sys.argv) > 1 else "https://example.com/ar.html"  # replace with published URL
teaser(2400, 3600, url).save(os.path.join(out, "teaser_print.png"), dpi=(100, 100))  # 24x36 in @100ppi
teaser(1000, 1500, url).save(os.path.join(out, "target.png"))  # tracking image: same art, smaller
print("ok")
