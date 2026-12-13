"""Audited 19-position short-tail right-angle header candidate."""
from kicad_agents.display_render_right_angle_short_family import part_id, prepare_for, stage
PART = part_id(19)
def prepare(recipes): return prepare_for(19, recipes)
if __name__ == '__main__':
    stage(19)
    print('Staged', PART)
