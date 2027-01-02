// swift-tools-version: 6.0
import PackageDescription

let package = Package(
    name: "ReadoutKit",
    platforms: [.macOS("27.3.1")],
    products: [.library(name: "ReadoutKit", targets: ["ReadoutKit"])],
    targets: [
        .target(name: "ReadoutKit"),
        .testTarget(name: "ReadoutKitTests", dependencies: ["ReadoutKit"])
    ]
)
