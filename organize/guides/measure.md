# Measure: what is taking up space

Run this with the real path of the skill folder, and quotes around the paths:

```text
python "<skill folder>/scripts/measure.py" "<project folder>"
```

If `python` does not exist, try `python3` or `py`. Without Python, do not install anything: take the size of the `.md` files in bytes, divide by 4, and check the links in `MAP.md` by searching.

The script only reads. Token counts are estimates. "Missing from the map" and "repeated" are hints: check before acting.

If the person only asked to measure, show the biggest problems in a short list, with a fix for each, and change nothing.
