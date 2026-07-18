init 9999 python:

    # Fetish Locator Week Three - Scene, CG, Extras & Endings Unlocker

    # 1) Override is_gallery_slot_unlocked to always return True.
    #    Defined in code/functions.rpy:270 — gates gallery slot access for
    #    scene replay, CG gallery, and bonus content.
    try:
        store.is_gallery_slot_unlocked = lambda *a, **kw: True
    except Exception:
        pass

    # 2) Make renpy.seen_image / renpy.seen_label always return True
    #    so gallery conditions based on seen content are satisfied.
    def _always_true(*a, **kw):
        return True

    renpy.seen_image = _always_true
    renpy.seen_label = _always_true

    # 3) Unlock all endings in the endings screen (code/screens/endings.rpy).
    #    check_ending_lock() checks persistent.reached_eXX for each ending.
    #    get_has_ending() checks persistent.has_eXX for each ending.
    #    finished_eXX is also set for completion tracking.
    for _n in range(1, 19):
        _num = f"{_n:02d}"
        try:
            setattr(store.persistent, f"reached_e{_num}", True)
        except Exception:
            pass
        try:
            setattr(store.persistent, f"has_e{_num}", True)
        except Exception:
            pass
        try:
            setattr(store.persistent, f"finished_e{_num}", True)
        except Exception:
            pass
