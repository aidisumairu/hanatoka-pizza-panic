/*
*	Pizza Panic: the title's description (the supported version by its data files' SHA-1, files-*.inc: also a zip in
*	any layout set up by them) on the Pizza Panic module.
*/

#include "pizzapanic/game/PizzaPanicGame.h"
#include "hanatoka/app/Main.h"


namespace
{
	hanatoka::pizzapanic::PizzaPanicTitle makeTitle()
	{
		hanatoka::pizzapanic::PizzaPanicTitle title;
		title.mInfo.mName = "Pizza Panic";
		title.mInfo.mOrganization = "Hanatoka";
		title.mInfo.mFolderName = "pizza-panic";
		title.mInfo.mVersion = "0.1.0";
		title.mInfo.mImageWidth = 800;		// shortcut: a guess until the inventory (P1) reads the original's display mode
		title.mInfo.mImageHeight = 600;
		title.mVersions.push_back({ "1.02", {
			{ "Maps/Level01", "01e0899e8b857b1bbd0f93aa654be8fa78c22ff1" },
			{ "wordlist.txt", "07678096737c0542c0fd9edc0ec16fbddf92f5ad" } }, {
#include "files-1.02.inc"
			} });
		return title;
	}
}


int main(int argc, char* argv[])
{
	hanatoka::pizzapanic::PizzaPanicGame game(makeTitle());
	return hanatoka::app::run(argc, argv, game);
}
