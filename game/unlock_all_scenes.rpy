init 9999 python:

    # Fetish Locator Week Three - Scene & Endings Unlocker
    # Unlocks all gallery scenes, CGs, extras, and endings.

    # 1) Override the game's custom gallery unlock function.
    #    Defined in code/functions.rpy:282 — gates gallery slot access.
    if hasattr(store, 'is_gallery_slot_unlocked'):
        store.is_gallery_slot_unlocked = lambda *a, **kw: True

    # 2) Make renpy.seen_image / renpy.seen_label always return True
    #    so gallery conditions based on seen content are satisfied.
    _orig_seen_image = renpy.seen_image
    _orig_seen_label = renpy.seen_label

    def _always_true(*a, **kw):
        return True

    renpy.seen_image = _always_true
    renpy.seen_label = _always_true

    # 3) Set persistent gallery/ending unlock flags if they exist.
    _p = store.persistent
    for _attr in ('gallery_unlock', 'gallery_unlocked'):
        if hasattr(_p, _attr):
            setattr(_p, _attr, True)
