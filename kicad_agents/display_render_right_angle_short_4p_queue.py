"""Reviewed 4-position short-tail right-angle header."""
from kicad_agents.display_render_right_angle_short_family import part_id, prepare_for, stage
PART = part_id(4)
def prepare(recipes): return prepare_for(4, recipes)
if __name__ == '__main__':
    stage(4)
    print('Staged', PART)
