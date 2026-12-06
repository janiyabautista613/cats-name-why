import os

LINE = "Our cat is called Chairman Meow because he holds a daily meeting at 6 a.m. on my chest and refuses to adjourn until breakfast is served."

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "output")
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(LINE)
