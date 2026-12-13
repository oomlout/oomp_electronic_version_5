"""Reviewed 6-position short-tail right-angle header."""
from kicad_agents.display_render_right_angle_short_family import part_id, prepare_for, stage
PART = part_id(6)
def prepare(recipes): return prepare_for(6, recipes)
if __name__ == '__main__':
    stage(6)
    print('Staged', PART)
