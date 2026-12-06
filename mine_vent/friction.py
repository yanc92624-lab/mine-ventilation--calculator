"""Mine ventilation friction-resistance calculation.

巷道摩擦阻力计算：

    R = α · L · U / S³     (N·s²/m⁸)
    h = R · Q²             (Pa)

Reference: standard mine ventilation theory (friction loss along a roadway).
"""

from __future__ import annotations

__version__ = "0.1.0"

__all__ = ["friction_resistance", "pressure_drop", "summarize"]


def friction_resistance(alpha, length, perimeter, area):
    """Return the friction resistance R of a roadway.

    alpha: friction coefficient (N·s²/m⁴)
    length: roadway length (m)
    perimeter: net perimeter of the roadway cross-section (m)
    area: net cross-section area (m²)
    """
    if alpha < 0 or length < 0 or perimeter < 0:
        raise ValueError("alpha, length and perimeter must be non-negative")
    if area <= 0:
        raise ValueError("area must be positive")
    return alpha * length * perimeter / area ** 3


def pressure_drop(resistance, airflow):
    """Return the friction pressure drop h = R · Q² (Pa)."""
    if resistance < 0:
        raise ValueError("resistance must be non-negative")
    return resistance * airflow ** 2


def summarize(alpha, length, perimeter, area, airflow):
    """Calculate R and h for one roadway and return them as a dict."""
    r = friction_resistance(alpha, length, perimeter, area)
    h = pressure_drop(r, airflow)
    return {"R": r, "h": h}


def main(argv=None):
    """Command-line entry: python -m mine_vent.friction --alpha ... ."""
    import argparse

    parser = argparse.ArgumentParser(
        description="Mine roadway friction-resistance calculator (R = α·L·U/S³, h = R·Q²)"
    )
    parser.add_argument("--alpha", type=float, required=True, help="friction coefficient α (N·s²/m⁴)")
    parser.add_argument("--length", type=float, required=True, help="roadway length L (m)")
    parser.add_argument("--perimeter", type=float, required=True, help="roadway perimeter U (m)")
    parser.add_argument("--area", type=float, required=True, help="cross-section area S (m²)")
    parser.add_argument("--airflow", type=float, required=True, help="airflow Q (m³/s)")
    args = parser.parse_args(argv)

    result = summarize(args.alpha, args.length, args.perimeter, args.area, args.airflow)
    print(f"R = {result['R']:.6f} N·s²/m⁸")
    print(f"h = {result['h']:.2f} Pa")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
