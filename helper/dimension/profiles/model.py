"""Part-space orthographic views. Units are mm. Origin at top left, Y down."""
from dataclasses import dataclass, field
from math import isfinite


def positive(*values):
    return all(type(v) in (float, int) and isfinite(v) and v > 0 for v in values)


def fmt(n):
    return f"{n:.2f}" if n == round(n, 2) else f"{n:g}"


@dataclass
class Profile:
    """A measured envelope with optional detail. Height adds an aligned profile."""
    title: str
    length: float
    width: float
    height: float = None
    reference: str = ""
    note: str = ""
    rows: list = field(default_factory=list)  # (label, formatted mm value)
    labels: dict = field(default_factory=dict)  # dimension text by length/width/height
    features: list = field(default_factory=list)
    plan: str = "Plan"
    side: str = "Elevation"
    span: tuple = None  # horizontal inner dimension (left, right, text)
    sources: dict = field(default_factory=dict)

    def __post_init__(self):
        if not positive(self.length, self.width) or (
                self.height is not None and not positive(self.height)):
            raise ValueError("Non-positive profile envelope")

    def rect(self, x, y, w, h, *, face="plan", style="body"):
        """Style is body (heavy), metal, coating, detail or hidden."""
        if not positive(w, h):
            raise ValueError("Invalid rectangle")
        self.features.append((face, "rect", style, x, y, w, h))

    def circle(self, x, y, radius, *, face="plan", style="body"):
        if not positive(radius):
            raise ValueError("Invalid radius")
        self.features.append((face, "circle", style, x, y, radius))

    def line(self, x, y, x2, y2, *, face="plan", style="detail"):
        self.features.append((face, "line", style, x, y, x2, y2))

    def validate(self):
        if self.span:
            a, b, label = self.span
            if not 0 <= a < b <= self.length or not label:
                raise ValueError("Invalid inner dimension")
        for face, shape, style, x, y, *args in self.features:
            if face not in ("plan", "side") or style not in (
                    "body", "metal", "coating", "detail", "axis", "hidden"):
                raise ValueError("Unknown view or style")
            depth = self.width if face == "plan" else self.height
            if not depth or not all(map(isfinite, [x, y, *args])):
                raise ValueError("Invalid projection")
            if shape == "rect":
                x2, y2 = x + args[0], y + args[1]
            elif shape == "circle":
                x2, y2 = x + args[0], y + args[0]
                x, y = x - args[0], y - args[0]
            else:
                x2, y2 = args
            if (min(x, x2, y, y2) < -1e-6 or max(x, x2) > self.length+1e-6
                    or max(y, y2) > depth+1e-6):
                raise ValueError("Detail outside measured envelope")
        return self
