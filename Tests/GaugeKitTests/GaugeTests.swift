import XCTest
import GaugeKit

final class GaugeTests: XCTestCase {
    func testBelowRange() {
        XCTAssertEqual(Gauge.percent(Int.min), 0)
        XCTAssertEqual(Gauge.percent(-1), 0)
    }

    func testInRange() {
        for value in 0...100 {
            XCTAssertEqual(Gauge.percent(value), value)
        }
    }

    func testAboveRange() {
        XCTAssertEqual(Gauge.percent(101), 100)
        XCTAssertEqual(Gauge.percent(Int.max), 100)
    }
}
