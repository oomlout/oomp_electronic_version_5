from helper.label.common import preview_example
from helper.label.layout import token
from helper.label.common import Label


def action(part):
    row = Label(part)
    if row.kind == "ic":
        function = row.get("device_type") or token(row.t[4]) or token(row.t[3])
        row.details = [
            function,
            row.join(
                row.rated("Supply", "supply_voltage", "supply"),
                row.rated("Out", "output_voltage"),
                row.rated("Iout", "output_current", "maximum_output_current"),
            ),
        ]
    elif row.kind == "diode":
        row.details = [
            token(row.t[3]).upper(),
            row.join(
                row.rated("Vz", "zener_voltage_nominal")
                or row.rated(
                    "Vr",
                    "maximum_dc_reverse_voltage",
                    "repetitive_peak_reverse_voltage",
                )
                or row.rated("VRWM", "reverse_standoff_voltage"),
                row.rated(
                    "If",
                    "forward_current",
                    "maximum_rectified_current",
                    "output_rectified_current",
                ),
            ),
        ]
    elif row.kind == "transistor":
        row.details = [
            row.join(
                row.get("transistor_polarity", "polarity") or token(row.t[5]),
                token(row.t[4]),
                token(row.t[6]),
            ),
            row.join(
                row.rated("Vds", "maximum_drain_source_voltage")
                or row.rated(
                    "Vce",
                    "maximum_collector_emitter_voltage",
                    "collector_emitter_breakdown_voltage",
                )
                or row.val("_volt"),
                row.rated("Id", "maximum_continuous_drain_current")
                or row.rated(
                    "Ic", "collector_current", "maximum_continuous_collector_current"
                )
                or row.val("_amp", "_milliamp"),
            ),
        ]
    else:
        row.details = [
            token(row.t[3]).upper(),
            row.join(row.rated("Supply", "supply_voltage"), row.get("interface")),
        ]
    row.details.append(row.package_detail)
    return row.finish()
