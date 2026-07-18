init 9999 python:

    import renpy

    # Fetish Locator Week Three - Scene Unlocker
    # Unlocks all gallery CGs, extras, and endings.

    # 1) Override the game's custom gallery unlock function.
    #    Defined in code/functions.rpy:282 — checks a dictionary of slot
    #    names to decide if a gallery entry is visible.
    if hasattr(store, 'is_gallery_slot_unlocked'):
        store.is_gallery_slot_unlocked = lambda *a, **kw: True

    # 2) Override renpy.seen_image / renpy.seen_label so that every
    #    gallery condition based on "have you seen this image/label"
    #    is always satisfied.
    renpy.seen_image = lambda *a, **kw: True
    renpy.seen_label = lambda *a, **kw: True

    # 3) Walk every Gallery object in the store and force all its
    #    buttons to report as unlocked.
    for _name in list(dir(store)):
        _obj = getattr(store, _name, None)
        if hasattr(_obj, 'buttons') and hasattr(_obj, 'button_list'):
            for _btn in _obj.button_list:
                _btn.check_unlock = lambda *a, **kw: True
