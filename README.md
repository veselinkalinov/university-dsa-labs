# University Data Structures and Algorithms Labs

Algorithms coursework from the Technical University of Sofia.

## Monte Carlo estimation of π

[Python source](Course%20Project/monte_carlo_visualization.py) · [Recorded animation](Course%20Project/monte_carlo.gif)

The program samples points uniformly in a square and plots the running estimate `4 × inside / total`. Each frame adds points and updates the plot. The error fluctuates from sample to sample. With independent uniform points, the estimator's standard error shrinks in proportion to `1 / sqrt(n)`.

```sh
python -m pip install matplotlib pillow
cd "Course Project"
python monte_carlo_visualization.py
```

Add `--save` to generate the GIF and a final PNG without opening a window. This mode seeds the random generator for repeatable output and writes to the current directory.
