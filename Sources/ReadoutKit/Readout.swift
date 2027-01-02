public enum Readout {
    public static func label(_ value: Int) -> String {
        if value < 0 {
            return "LOW"
        } else if value < 80 {
            return "OK"
        } else if value < 100 {
            return "HIGH"
        } else {
            return "FULL"
        }
    }
}
