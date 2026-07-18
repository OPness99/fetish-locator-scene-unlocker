# Fetish Locator Week Three - Scene Unlocker Mod

A mod for **Fetish Locator Week Three** that unlocks all gallery scenes, CGs, extras, and endings.

## What It Unlocks

- All gallery scenes (fully replayable from the gallery)
- All CG images
- All extras
- All endings

## Installation

1. Download the file `unlock_all_scenes.rpy` from this repository.
2. Navigate to your game installation folder:
   ```
   Steam\steamapps\common\Fetish Locator Week Three\game\
   ```
3. Copy `unlock_all_scenes.rpy` into the `game` folder.
4. Launch the game. Everything is unlocked automatically on startup.

## Uninstallation

Delete `unlock_all_scenes.rpy` from the `game` folder.

## Compatibility

- Game version: Week 3 v3.4.8+
- Platform: Windows (should also work on Linux/Mac)

## How It Works

The mod is a single Ren'Py script that runs at init priority 9999, after all game scripts are loaded. It:

- Overrides `is_gallery_slot_unlocked` to always return True (unlocks all gallery scenes, CGs, and extras)
- Overrides `renpy.seen_image` and `renpy.seen_label` to always return True (marks all content as "seen")
- Sets all `persistent.reached_eXX` and `persistent.has_eXX` flags to True (unlocks all 18 endings in the Endings menu)

No game files are modified.

## Troubleshooting

If the game crashes on startup after installing the mod, try deleting any `.rpyc` cache files from the `game` folder (e.g. `unlock_all_scenes.rpyc`) and the `cache` folder inside your Ren'Py app data directory (`%APPDATA%\RenPy\FetishLocator-Week3\cache`).

## Notes

- The mod runs silently on startup with no popups or notifications.
- It only adds one file and does not modify any existing game files.
- Save data is unaffected - you can remove the mod at any time.

## About

A mod for Fetish Locator Week Three that unlocks all gallery content.
