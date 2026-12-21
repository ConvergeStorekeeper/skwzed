# free signals: https://194-242-56-10.sslip.io/m/gh
"""Market regime detection for backtest analysis."""

from .detector import (
    Regime,
    RegimeDetector,
    RegimeResult,
    RegimeSegment,
    detect_regimes,
)

__all__ = [
    "Regime",
    "RegimeDetector",
    "RegimeResult",
    "RegimeSegment",
    "detect_regimes",
]
