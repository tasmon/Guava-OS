import QtQuick

Rectangle {
    id: root
    color: "#14101f"
    property int stage

    Rectangle {
        anchors.fill: parent
        gradient: Gradient {
            GradientStop { position: 0.0; color: "#14101f" }
            GradientStop { position: 1.0; color: "#2c1642" }
        }
    }

    Image {
        id: logo
        source: "images/logo.svg"
        width: 160
        height: 160
        sourceSize: Qt.size(160, 160)
        anchors.centerIn: parent
        anchors.verticalCenterOffset: -30
        opacity: 0
        NumberAnimation on opacity { from: 0; to: 1; duration: 700 }
    }

    Text {
        anchors.horizontalCenter: parent.horizontalCenter
        anchors.top: logo.bottom
        anchors.topMargin: 22
        text: "Guava OS"
        color: "white"
        font.pixelSize: 34
        font.weight: Font.DemiBold
    }
}
