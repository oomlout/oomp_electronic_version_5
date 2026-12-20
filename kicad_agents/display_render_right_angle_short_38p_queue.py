"""Audited 38-position short-tail right-angle header candidate."""
from kicad_agents.display_render_right_angle_short_family import part_id, prepare_for, stage
PART = part_id(38)
def prepare(recipes): return prepare_for(38, recipes)
if __name__ == '__main__':
    stage(38)
    print('Staged', PART)
