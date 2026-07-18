init 9999 python:
    # Fetish Locator Week Three - Scene Unlocker Mod
    # Unlocks all gallery scenes, CGs, extras, and endings.

    # Override the game's gallery unlock check function to always return True.
    # This is the function defined at game/code/functions.rpy line 282
    # that controls whether gallery slots are accessible.
    if hasattr(store, 'is_gallery_slot_unlocked'):
        store.is_gallery_slot_unlocked = lambda *args, **kwargs: True

    # Also ensure any gallery objects have their button check bypassed.
    # The game uses gallery.check_unlock() which calls conditions.
    # We patch the Gallery class to make all buttons unlocked.
    import renpy

    _original_gallery_init = renpy.display.behavior.Button.check_click

    # Override renpy.seen_image to always return True so unlock conditions
    # based on seen images are always satisfied.
    _original_seen_image = renpy.seen_image
    renpy.seen_image = lambda *args, **kwargs: True

    # Override renpy.seen_label to always return True so unlock conditions
    # based on seen labels are always satisfied.
    _original_seen_label = renpy.seen_label
    renpy.seen_label = lambda *args, **kwargs: True
