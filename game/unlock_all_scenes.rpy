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

    # 3) Find Gallery objects in the store and force their buttons
    #    to report as unlocked. We skip objects that raise on attribute
    #    access (Ren'Py store objects like 'config' throw exceptions).
    for _name in list(dir(store)):
        try:
            _obj = getattr(store, _name)
        except Exception:
            continue
        try:
            _bl = _obj.button_list
        except Exception:
            continue
        if not _bl:
            continue
        for _btn in _bl:
            _btn.check_unlock = lambda *a, **kw: True
