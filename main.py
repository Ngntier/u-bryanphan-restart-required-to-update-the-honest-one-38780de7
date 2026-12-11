import os

POPUP = (
    "Restart required to install updates: yes, we can see the unsaved report, "
    "40 tabs and a meeting in six minutes — that's why we're asking now. "
    "[Reboot] [Haunt me hourly]"
)


def main():
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(POPUP)


if __name__ == "__main__":
    main()
