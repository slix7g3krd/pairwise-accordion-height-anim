import pytest
import web.accordion as mod

CASES = [
    ("acc_measure_anim", (1,)),
    ("acc_state_converge", (1,)),
    ("acc_nested_recalc", (1,)),
    ("acc_lazy_remeasure", (1,)),
    ("acc_scroll_exclusive", (1,)),
    ("acc_content_cache", (1,)),
    ("load_accordion", (1,)),
    ("build_accordion", (1,)),
    ("render_accordion", (1,)),
    ("validate_accordion", (1,)),
    ("metrics_accordion", (1,)),
    ("audit_accordion", (1,)),
    ("fallback_accordion", (1,)),
    ("determinism_accordion", (1,)),
    ("replay_accordion", (1,)),
]

@pytest.mark.parametrize("fn_name,args", CASES)
def test_contract(fn_name, args):
    fn = getattr(mod, fn_name)
    assert fn(*args) is not None
