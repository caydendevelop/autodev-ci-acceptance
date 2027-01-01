public enum Gauge {
    public static func percent(_ value: Int) -> Int {
        return min(100, max(0, value))
    }
}
