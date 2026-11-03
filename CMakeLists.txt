#	Pizza Panic on Hanatoka Engine: the game's executable (hanatoka_add_game) from Hanatoka's libraries and the Pizza
#	Panic module (hanatoka::pizzapanic_game). Nothing of the game is in this repo: the player's installed copy is set up
#	at the first start.
#
#	Hanatoka: the `hanatoka` git submodule, else the sibling checkout ../hanatoka-engine (HANATOKA_DIR).
#
#	cmake --preset msvc && cmake --build --preset msvc-debug
#	build/msvc/bin/Debug/pizzapanic.exe [-setup=FOLDER_OR_ZIP] [-dev]   (the first start sets up the game's data)

cmake_minimum_required(VERSION 3.28)

project(HanatokaPizzaPanic
	VERSION 0.1.0
	DESCRIPTION "Pizza Panic on Hanatoka Engine"
	LANGUAGES C CXX)

if (EXISTS "${CMAKE_CURRENT_SOURCE_DIR}/hanatoka/CMakeLists.txt")
	set(HANATOKA_DEFAULT_DIR "${CMAKE_CURRENT_SOURCE_DIR}/hanatoka")
else()
	set(HANATOKA_DEFAULT_DIR "${CMAKE_CURRENT_SOURCE_DIR}/../hanatoka-engine")
endif()
set(HANATOKA_DIR "${HANATOKA_DEFAULT_DIR}" CACHE PATH "Hanatoka Engine checkout")
set(CMAKE_RUNTIME_OUTPUT_DIRECTORY "${CMAKE_BINARY_DIR}/bin")
add_subdirectory("${HANATOKA_DIR}" hanatoka)

hanatoka_add_game(hanatoka_pizzapanic
	OUTPUT_NAME pizzapanic
	SOURCES source/Main.cpp
	WIN32)		# no console window for players (a terminal that starts it still gets the log)
target_link_libraries(hanatoka_pizzapanic PRIVATE hanatoka::pizzapanic_game)
hanatoka_embed_touch_art(hanatoka_pizzapanic source/pizzapanic_touch_ui/svg		# the touch controls' art (the user's own; generate_assets.py beside it)
	NAMES analog_base analog_knob btn_jump btn_pause)
hanatoka_package_game(hanatoka_pizzapanic)		# the player package: cpack --config build/<preset>/CPackConfig.cmake -C Release (Windows zip, Linux AppImage; Android: --target apk)
