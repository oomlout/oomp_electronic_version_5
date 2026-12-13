"""Reviewed single-position member of the short-tail right-angle header family."""
from kicad_agents.display_render_right_angle_short_family import part_id, prepare_for, stage
PART = part_id(1)
def prepare(recipes): return prepare_for(1, recipes)
if __name__ == '__main__':
    stage(1)
    print('Staged', PART)
