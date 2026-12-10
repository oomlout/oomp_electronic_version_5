"""Normal populate -> working_oomp -> Roboclick generation; preserve PNGs."""

import argparse
import os

from action_regenerate_all import REPOSITORY_ROOT, run_actions
import action_generate_navigation
import working_oomp
import working_oomp_populate


def generate(filter_text, *, exact=False, package_kicad=True, update_navigation=True):
    if not filter_text.strip():
        raise ValueError("Give a part ID or family prefix; use action_regenerate_all.bat for a full rebuild.")
    os.chdir(REPOSITORY_ROOT)
    filters = [filter_text]
    if exact:
        working_oomp_populate.main(exact_part_id=filter_text)
        working_oomp.main(exact_part_ids=[filter_text], regenerate_pngs=False)
    else:
        working_oomp_populate.main()
        working_oomp.main(filter=filters, regenerate_pngs=False)
    if update_navigation:
        action_generate_navigation.generate(filter_text=filter_text)
    else:
        print("Navigation update deferred; regenerate navigation before considering this build complete.")
    selection = {"exact_part_id": filter_text} if exact else {"filter_text": filters}
    action_count, skipped = run_actions(
        **selection,
        regenerate_pngs=False,
        honour_normal_gates=True,
    )
    pcb_mountable = True
    if exact:
        import yaml
        source = REPOSITORY_ROOT / "parts_source" / filter_text / "working.yaml"
        pcb_mountable = yaml.safe_load(source.read_text(encoding="utf-8")).get("pcb_mountable") is not False
    if pcb_mountable and package_kicad:
        from kicad_agents.kicad_library_agent import package_libraries
        package_libraries(REPOSITORY_ROOT / "parts", REPOSITORY_ROOT / "kicad_libraries")
    elif pcb_mountable:
        print("Shared KiCad library packaging deferred; package the full library before considering this build complete.")
    print(f"Generated {filter_text}: {action_count} actions; {skipped} browser actions skipped. Existing PNGs retained.")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--filter", required=True, help="OOMP part ID or family prefix to generate")
    parser.add_argument("--exact", action="store_true", help="Populate and generate just the supplied full part ID")
    parser.add_argument("--check", action="store_true", help="Validate one new YAML definition without writing catalogue outputs")
    args = parser.parse_args()
    if args.check:
        if not args.exact:
            parser.error("--check requires --exact and a full part ID")
        working_oomp_populate.main(exact_part_id=args.filter, check_definition=True)
        print(f"Validated {args.filter}")
        return
    generate(args.filter, exact=args.exact)


if __name__ == "__main__":
    main()
