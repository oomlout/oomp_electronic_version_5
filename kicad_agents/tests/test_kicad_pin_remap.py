import pytest
from kicad_agents import kicad_library_agent as agent
from kicad_agents import kicad_sexpr as sx


def test_remap_preserves_connectivity_and_matches_manufacturer_numbers():
    symbol = sx.parse('''(symbol "array" (symbol "array_1_1"
      (pin passive line (at 0 0 0) (name "R1.1") (number "1"))
      (pin passive line (at 0 1 0) (name "R1.2") (number "4"))
      (pin passive line (at 1 0 0) (name "R2.1") (number "2"))
      (pin passive line (at 1 1 0) (name "R2.2") (number "3"))))''')
    footprint = sx.parse('''(footprint "array" (pad "1" smd rect (at 0 0))
      (pad "2" smd rect (at 1 0)) (pad "3" smd rect (at 1 1))
      (pad "4" smd rect (at 0 1)))''')
    mapping = {'numbers': {'1':'1', '2':'2', '3':'4', '4':'3'}, 'evidence':'datasheet'}
    agent.remap_pin_numbers(symbol, [footprint], mapping)
    pins = sx.children(sx.children(symbol, 'symbol')[0], 'pin')
    assert {str(sx.child(p, 'name')[1]): str(sx.child(p, 'number')[1]) for p in pins} == {
        'R1.1':'1', 'R1.2':'3', 'R2.1':'2', 'R2.2':'4'}
    assert [str(p[1]) for p in sx.children(footprint, 'pad')] == ['1','2','4','3']


def test_remap_rejects_footprint_that_does_not_match_symbol():
    symbol = sx.parse('(symbol "a" (symbol "a_1_1" (pin passive line (number "1")) (pin passive line (number "2"))))')
    footprint = sx.parse('(footprint "a" (pad "1" smd rect))')
    with pytest.raises(ValueError, match='footprint pads'):
        agent.remap_pin_numbers(symbol, [footprint], {'numbers':{'1':'2','2':'1'}})
