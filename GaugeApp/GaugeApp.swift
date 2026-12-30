import SwiftUI

@main
struct GaugeApp: App {
    var body: some Scene {
        WindowGroup {
            VStack {
                Text("Reading")
                ProgressView(value: Double(Gauge.percent(125)), total: 100)
                    .frame(width: 220)
                Text("\(Gauge.percent(125))%")
            }
            .padding(28)
        }
    }
}
