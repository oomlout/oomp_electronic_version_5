import argparse
import copy
#import working_scad

def main(**kwargs):

    part_id = kwargs.pop("part_id", None)
    if part_id:
        # Use the same populate, enrichment and Roboclick build actions as the
        # full run, limited to one exact part and without touching other parts.
        from action_generate import generate
        generate(part_id, exact=True)
        return

    if False:
        import action_delete_generated_files
        action_delete_generated_files.main(**kwargs)

    kwargs["run_oomp_populate"] = True

    kwargs["run_oomp"] = True

    kwargs["run_action"] = True
    #kwargs["run_action"] = False

    kwargs["run_scad"] = True

    kwargs["run_svg"] = True

    kwargs["generate_stl"] = True

    import working
    working.run(**kwargs)

if __name__ == '__main__':
    parser = argparse.ArgumentParser(description='Run the full OOMP build, or one exact part through its build pipeline.')
    parser.add_argument('--part', dest='part_id', help='Build only this exact OOMP part ID')
    main(**vars(parser.parse_args()))
