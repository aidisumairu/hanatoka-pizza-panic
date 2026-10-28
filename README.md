# Pizza Panic on Hanatoka Engine

**Powered by [Hanatoka Engine](https://github.com/aidisumairu/hanatoka-engine)**

A native rebuild of Arcade Lab's **Pizza Panic** (2007) on Hanatoka Engine, from the reverse engineering of the
original. **Nothing of the game is in this repo**: you need your own copy of the full version.

Supported (identified by the SHA-1 of its data files): **1.02**. The first start asks for the installed game's folder
(or a zip of it) and copies its data (`Maps/`, `Graphics/`, `TileSets/`, `Audio/`, `wordlist.txt`) into Hanatoka's
user folder; the executable isn't needed.

## Where it stands (2026-10-28)

Started: the data setup and a stand-in picture. The engine's TASKS.md and this repo's TASKS.md have the milestones.

## Build and run

Hanatoka Engine is a git submodule (`hanatoka/`), which has libhanahanu as its own submodule. After cloning, run
`git submodule update --init --recursive`. Without it, the sibling checkout `../hanatoka-engine` is used.

    cmake --preset msvc
    cmake --build --preset msvc-debug
    build/msvc/bin/Debug/pizzapanic.exe

## License

MIT, by aidisumairu (LICENSE). Pizza Panic is Arcade Lab's; this repo holds none of its files.
