"""Shared drawer-label text handling. Physical layout lives in layout.py."""

from helper.label.layout import bip39, clean, package_token, token, width


class Label:
    def __init__(self, part):
        kind = part.get("taxonomy_2", "component")
        t = {i: str(part.get(f"taxonomy_{i}", "")) for i in range(3, 14)}
        e = part.get("electrical") or {}

        def get(*keys):
            return next((clean(e[k]) for k in keys if clean(e.get(k))), "")

        def val(*suffixes):
            return next((token(v) for v in t.values() if v.endswith(suffixes)), "")

        def join(*values):
            return " | ".join(v for v in values if v)

        def rated(label, *keys):
            value = get(*keys)
            return f"{label} {value}" if value else ""

        def rating(value):
            return value if len(value) <= 70 else ""

        mpn = clean(
            part.get("part_number_manufacturer")
            or part.get("part_number_generic")
            or str(part.get("taxonomy_15", "")).upper()
        )
        package = token(package_token(part)).upper()
        if kind in ("diode", "sensor", "switch"):
            package = token(t[4]).upper()
        if kind == "potentiometer":
            package = token(part.get("taxonomy_form_factor") or t[3]).upper()
        # Long package descriptions belong in supporting text, not tiny header type.
        package_detail = ""
        if width(package, 1.85) > 24:
            package_detail = package
            package = (
                "SMD"
                if any(
                    x in package for x in ("SMD", "SOT", "SOIC", "LGA", "QFN", "QFP")
                )
                else ("THT" if "THT" in package else "")
            )
        hero = mpn or token(t[4]) or token(t[3]) or clean(part.get("name_short"))
        details = []
        self.part = part
        self.kind = kind
        self.t = t
        self.e = e
        self.get = get
        self.val = val
        self.join = join
        self.rated = rated
        self.rating = rating
        self.mpn = mpn
        self.package = package
        self.package_detail = package_detail
        self.hero = hero
        self.details = details

    def finish(self):
        part, kind, mpn, hero, details, package = (
            self.part,
            self.kind,
            self.mpn,
            self.hero,
            self.details,
            self.package,
        )
        if not hero:
            hero = mpn or clean(part.get("name_short")) or token(kind).upper()
        if mpn and mpn.casefold() != hero.casefold():
            details.append(mpn)
        lcsc = clean(part.get("part_number_lcsc"))
        if lcsc:
            details.append("LCSC " + lcsc)
        overrides = part.get("label_drawer_overrides") or {}
        return dict(
            type=clean(overrides.get("type", token(kind).upper())),
            package=clean(overrides.get("package", package)),
            primary=clean(overrides.get("primary", hero)),
            details=overrides.get("details", [v for v in details if v]),
            bip39=bip39(part),
        )


def preview_example(values, result):
    from helper.label.layout import layout, render

    return render(layout(values["part"]), "3x2")
