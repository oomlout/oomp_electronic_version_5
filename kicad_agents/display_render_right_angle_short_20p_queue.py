"""Reviewed 20-position member of the short-tail right-angle header family."""
from kicad_agents.display_render_right_angle_short_family import part_id, prepare_for, stage
PART = part_id(20)
def prepare(recipes): return prepare_for(20, recipes)
if __name__ == '__main__':
    stage(20)
    print('Staged', PART)
