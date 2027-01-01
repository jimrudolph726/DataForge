import QtQuick
import QtQuick.Controls
import QtQuick.Layouts
import QtQuick.Shapes

ApplicationWindow {
    id: root
    width: 1280
    height: 800
    visible: true
    title: "DataForge  /  P-01  ·  Quick"
    Shortcut { sequence: "F6"; onActivated: area.forceActiveFocus() }
    ColumnLayout {
        anchors.fill: parent
        anchors.margins: 10
        RowLayout {
            Label { text: "Node" }
            SpinBox {
                Accessible.name: "Node"
                from: 1; to: lab.size; value: lab.current; editable: true
                onValueModified: lab.select(value)
            }
            Button { text: "Add"; onClicked: lab.add() }
            Label { text: "Target" }
            SpinBox {
                id: targetBox
                Accessible.name: "Target"
                from: 1; to: lab.size; value: 2; editable: true
            }
            Button { text: "Connect"; onClicked: lab.link(targetBox.value) }
            Label { text: "Minimum" }
            SpinBox {
                Accessible.name: "Minimum"
                from: 1; to: 9999; value: 100; editable: true
                onValueModified: lab.configure(value)
            }
            Button { text: "−"; implicitWidth: 44; onClicked: area.zoom(1/1.1) }
            Button { text: "+"; implicitWidth: 44; onClicked: area.zoom(1.1) }
            Button { text: "Run"; onClicked: lab.run("success") }
            Button { text: "Fail"; onClicked: lab.run("failure") }
            Button { text: "Cancel"; onClicked: lab.request() }
        }
        Label { text: lab.info }
        Rectangle {
            id: area
            color: "#eef3f6"
            clip: true
            Layout.fillWidth: true
            Layout.fillHeight: true
            activeFocusOnTab: true
            border.color: activeFocus ? "#09796c" : color
            Accessible.name: "Graph. Arrows move selection. Shift arrows pan."
            Accessible.role: Accessible.Pane
            function zoom(factor, px=width/2, py=height/2) {
                if (world.scale*factor < 0.25 || world.scale*factor > 3) return
                world.x = px - (px-world.x)*factor
                world.y = py - (py-world.y)*factor
                world.scale *= factor
            }
            Keys.onPressed: event => {
                let dx = Number(event.key === Qt.Key_Right) - Number(event.key === Qt.Key_Left)
                let dy = Number(event.key === Qt.Key_Down) - Number(event.key === Qt.Key_Up)
                if (!dx && !dy) return
                if (event.modifiers & Qt.ShiftModifier) {
                    world.x -= dx*32
                    world.y -= dy*32
                } else {
                    let item = cards.itemAt(lab.current-1)
                    item.x += dx*8
                    item.y += dy*8
                    lab.move(item.index, item.x, item.y)
                }
                event.accepted = true
            }
            MouseArea {
                anchors.fill: parent
                drag.target: world
                onPressed: area.forceActiveFocus()
            }
            WheelHandler {
                target: null
                onWheel: event => area.zoom(event.angleDelta.y > 0 ? 1.1 : 1/1.1, event.x, event.y)
            }
            Item {
                id: world
                width: area.width; height: area.height
                transformOrigin: Item.TopLeft
                Repeater {
                    id: cards
                    model: lab.size
                    delegate: Rectangle {
                        id: card
                        required property int index
                        property bool selected: lab.current === index+1
                        width: 168; height: 66; radius: 9
                        color: selected ? "#e2faf4" : "white"
                        border.width: 2
                        border.color: selected ? "#09796c" : "#acbcc6"
                        Component.onCompleted: {
                            let pos = lab.point(index)
                            x = pos[0]; y = pos[1]
                        }
                        Accessible.name: lab.label(index)
                        Accessible.role: Accessible.Button
                        Accessible.onPressAction: lab.select(index+1)
                        Text { x: 14; y: 11; color: "#18334a"; text: lab.label(card.index) }
                        Text { x: 14; y: 34; color: "#18334a"; text: card.selected ? "Selected" : "Table" }
                        MouseArea {
                            anchors.fill: parent
                            drag.target: card
                            onPressed: {
                                area.forceActiveFocus()
                                lab.select(card.index+1)
                            }
                            onReleased: lab.move(card.index, card.x, card.y)
                        }
                    }
                }
                Repeater {
                    model: lab.links
                    delegate: Shape {
                        id: linkShape
                        required property var modelData
                        property var a: cards.count > modelData[0] ? cards.itemAt(modelData[0]) : null
                        property var b: cards.count > modelData[1] ? cards.itemAt(modelData[1]) : null
                        z: -1
                        visible: !!a && !!b
                        ShapePath {
                            strokeColor: "#708b99"; strokeWidth: 2; fillColor: "transparent"
                            startX: linkShape.a ? linkShape.a.x+168 : 0
                            startY: linkShape.a ? linkShape.a.y+33 : 0
                            PathCubic {
                                x: linkShape.b ? linkShape.b.x : 0
                                y: linkShape.b ? linkShape.b.y+33 : 0
                                control1X: linkShape.a ? linkShape.a.x+210 : 0
                                control1Y: linkShape.a ? linkShape.a.y+33 : 0
                                control2X: x-42; control2Y: y
                            }
                        }
                    }
                }
            }
        }
        RowLayout {
            Layout.fillWidth: true
            Repeater {
                model: ["Account", "Amount", "Region"]
                Label { required property string modelData; text: modelData; Layout.fillWidth: true; Layout.preferredWidth: 1 }
            }
        }
        TableView {
            id: table
            Layout.fillWidth: true
            Layout.preferredHeight: 166
            Accessible.name: "Synthetic sample"
            activeFocusOnTab: true
            clip: true
            model: sample
            columnWidthProvider: function(column) { return Math.floor(table.width/3) }
            onWidthChanged: forceLayout()
            Keys.onDownPressed: contentY = Math.min(Math.max(0, contentHeight-height),contentY+28)
            Keys.onUpPressed: contentY = Math.max(0,contentY-28)
            ScrollBar.vertical: ScrollBar {}
            delegate: Rectangle {
                required property int row
                required property var display
                implicitWidth: 180; implicitHeight: 28
                color: row%2 ? "#eef3f6" : "white"
                Text { anchors.verticalCenter: parent.verticalCenter; x: 6; color: "#18334a"; text: parent.display }
            }
        }
        Label { text: lab.status }
    }
}
