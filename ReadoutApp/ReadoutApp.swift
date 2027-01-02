import SwiftUI

@main
struct ReadoutApp: App {
    var body: some Scene {
        WindowGroup {
            VStack {
                Text("Reading 85")
                Text(Readout.label(85)).font(.title)
            }
            .padding()
        }
    }
}
