// swift-tools-version: 6.0
import PackageDescription

let package = Package(
    name: "GaugeKit",
    platforms: [.macOS("27.3.1")],
    products: [.library(name: "GaugeKit", targets: ["GaugeKit"])],
    targets: [
        .target(name: "GaugeKit"),
        .testTarget(name: "GaugeKitTests", dependencies: ["GaugeKit"])
    ]
)
