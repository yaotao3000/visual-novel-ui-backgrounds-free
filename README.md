# Afterword · Visual novel UI & backgrounds for Ren’Py and Godot

Two settings, one conversation. Run the Sakura Cream scene in **Ren’Py 8.5.3**
or **Godot 4.6**. Swap the hilltop station for the morning café and test the
same line in English and Chinese.

[Get the starter ZIP](https://github.com/yaotao3000/visual-novel-ui-backgrounds-free/releases/download/v2.0.0/afterword-open-starter-2.0.0.zip) · [Browser preview](https://small-hours-assets.vercel.app/visual-novel-ui#studio) · [18-second walkthrough](https://www.youtube.com/shorts/wgswPwY2vZY)

![Cherry trees beside a hilltop station](backgrounds/1920x1080/bg-05-station-sakura.jpg)

## Run one scene

1. Extract the archive. The two engine projects are standalone. Pick either one.
2. In the Ren’Py launcher, point the projects directory to `examples` and launch
   `renpy`. In Godot, import `examples/godot4/project.godot` and press F5.
3. Continue to a choice, save and restore the branch. Replace the dialogue in
   `story.rpy` or the EN and ZH arrays in `main.gd`. Use the scene control to switch backgrounds.

## Inventory

| Folder | Included |
|---|---|
| themes/02_sakura_cream | 62 text-free states, 124 PNG slices, 62 SVGs and two atlases with JSON rectangles |
| backgrounds/1920x1080 | Morning café and hilltop station in PNG and JPG |
| audio | Eight UI effects, each in 48 kHz WAV and OGG Vorbis |
| examples | Ready-to-run projects with local copies of the same starter art and sound |

Open **COMPONENTS.html** offline to inspect borders and play cues. Slice guides
are in left, top, right, bottom order at 1×. Double them for 2× textures. In
Unity, enter the guides in left, bottom, right, top order in the Sprite Editor.
For Web, use CSS border-image with top, right, bottom, left and fill.

## Licenses and tools

Original example code is MIT. Artwork and sounds here are CC BY 4.0. Font files
retain SIL OFL 1.1. See [credits and attribution](CREDITS.md). This edition
contains the free starter assets only. The studio selected the two backgrounds
from Gemini outputs. AI assisted the procedural SVGs, DSP code, examples and writing.

[Afterword on itch.io](https://yaotao3000.itch.io/afterword-visual-novel-ui) includes
the six-theme commercial edition and a separate game-use license.
