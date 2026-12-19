![RGL Home Dashboard](docs/banner.svg)

# RGL Home Dashboard

[Polski](README.pl.md) · [MIT](LICENSE) · [Validation](docs/VALIDATION.md)

Offline responsive Home Assistant state viewer inspired by the RGL Smart Home panel. Converts a user-provided state export into an escaped, read-only HTML overview.

![Workflow](docs/flow.svg)

## Quick start

Python 3.9+ and browser. Input: JSON array of Home Assistant state records.

    git clone https://github.com/RGL-Ai-Lab/RGL-Home-Dashboard.git
    cd RGL-Home-Dashboard
    python3 home_dashboard.py examples/states.json > home.html

## Scope and limitations

Offline read-only edition; not a live Home Assistant integration, camera viewer, remote control or authentication system. Only selected attributes are rendered. Real state exports may contain private information; keep them local and do not publish them. Unavailable state is never represented as off.

## Tests

    python3 -B -m unittest -v

[RGL Open Source](https://github.com/RGL-Ai-Lab) · [YouTube](https://www.youtube.com/channel/UCF1jxJh6JCfRQazdSQlh79g) · [Patronite](https://patronite.pl/retrogaminglab)

## Screenshots

Actual isolated Chromium rendering with fictional demo data.

![Synthetic Home Assistant state export](docs/RGL-Home-Dashboard.png)
