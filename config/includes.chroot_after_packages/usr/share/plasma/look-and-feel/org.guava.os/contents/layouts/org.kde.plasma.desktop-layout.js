// Guava OS default desktop: one clean taskbar at the bottom (launcher and pinned apps in the centre,
// system tray and clock on the right) and the Guava Pink wallpaper.
var plasma = getApiVersion(1);

var layout = {
    "desktops": [
        {
            "applets": [],
            "config": {
                "/": {
                    "formfactor": "0",
                    "immutability": "1",
                    "lastScreen": "0",
                    "wallpaperplugin": "org.kde.image"
                },
                "/Wallpaper/org.kde.image/General": {
                    "Image": "file:///usr/share/wallpapers/Guava-Pink/"
                }
            },
            "wallpaperPlugin": "org.kde.image"
        }
    ],
    "panels": [
        {
            "alignment": "center",
            "applets": [
                {
                    "config": {"/Configuration/General": {"expanding": "true"}},
                    "plugin": "org.kde.plasma.panelspacer"
                },
                {
                    "config": {"/Configuration/General": {"icon": "guava-os"}},
                    "plugin": "org.kde.plasma.kickoff"
                },
                {
                    "config": {"/Configuration/General": {
                        "launchers": "applications:guava-browser.desktop,applications:org.kde.dolphin.desktop,applications:org.kde.konsole.desktop,applications:org.kde.kwrite.desktop,applications:org.kde.discover.desktop,applications:systemsettings.desktop"
                    }},
                    "plugin": "org.kde.plasma.icontasks"
                },
                {
                    "config": {"/Configuration/General": {"expanding": "true"}},
                    "plugin": "org.kde.plasma.panelspacer"
                },
                {"plugin": "org.kde.plasma.systemtray"},
                {"plugin": "org.kde.plasma.digitalclock"},
                {"plugin": "org.kde.plasma.showdesktop"}
            ],
            "config": {
                "/": {"formfactor": "2", "immutability": "1", "lastScreen": "0", "wallpaperplugin": "org.kde.image"}
            },
            "height": 46,
            "hiding": "none",
            "location": "bottom",
            "maximumLength": 3840,
            "minimumLength": 800,
            "offset": 0
        }
    ],
    "serializationFormatVersion": "1"
};

plasma.loadSerializedLayout(layout);
