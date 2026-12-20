"""Reviewed 40-position member of the short-tail right-angle header family."""
from kicad_agents.display_render_right_angle_short_family import part_id, prepare_for, stage
PART = part_id(40)
def prepare(recipes): return prepare_for(40, recipes)
if __name__ == '__main__':
    stage(40)
    print('Staged', PART)
