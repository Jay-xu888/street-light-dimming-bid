---
title: Street Light Dimming Bid Calculator
sdk: static
app_file: index.html
---
# Street light dimming and service fees

[Online calculator](https://huggingface.co/spaces/JieyaoLighting/street-light-dimming-bid) | [Zenodo study](https://doi.org/10.5281/zenodo.25818745) | [216 cases](cases.csv)

Open index.html locally. Use one currency throughout. Example A compares a local timer and a network. Example B uses fixed output instead. The package includes guide.html, study.pdf and the original chart. Run python model.py with assertions enabled to regenerate cases.csv using the standard library. Annual kWh savings can be negative. A negative signed ceiling means that even zero premium cannot recover operating costs through energy alone.

By Jay, [Jieyao Lighting](https://www.jieyaolighting.com/). Copyright 2026 Jay. All rights reserved. No measured data or actual prices are represented.
