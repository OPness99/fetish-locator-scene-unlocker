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

    # 3) Override endings functions to always unlock everything.
    #    check_ending_lock() at code/functions.rpy:18 — gates ending visibility
    #    in the Endings menu (fl_endings screen at code/screens/endings.rpy).
    #    get_has_ending() at code/functions.rpy:10 — gates the Play button.
    try:
        store.check_ending_lock = lambda *a, **kw: True
    except Exception:
        pass
    try:
        store.get_has_ending = lambda *a, **kw: True
    except Exception:
        pass
