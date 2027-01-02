import XCTest
import ReadoutKit

final class ReadoutTests: XCTestCase {
    func testIntMin() {
        XCTAssertEqual(Readout.label(Int.min), "LOW")
    }

    func testBelowZero() {
        XCTAssertEqual(Readout.label(-1), "LOW")
    }

    func testZero() {
        XCTAssertEqual(Readout.label(0), "OK")
    }

    func testMiddle() {
        XCTAssertEqual(Readout.label(42), "OK")
    }

    func testEndOfOk() {
        XCTAssertEqual(Readout.label(79), "OK")
    }

    func testHighBoundary() {
        XCTAssertEqual(Readout.label(80), "HIGH")
    }

    func testHigh() {
        XCTAssertEqual(Readout.label(85), "HIGH")
    }

    func testEndOfHigh() {
        XCTAssertEqual(Readout.label(99), "HIGH")
    }

    func testFullBoundary() {
        XCTAssertEqual(Readout.label(100), "FULL")
    }

    func testIntMax() {
        XCTAssertEqual(Readout.label(Int.max), "FULL")
    }
}
