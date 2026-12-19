// Read the text of a scanned PDF with the Mac's built-in text recognition (Apple Vision).
//
//   swiftc -O scripts/ocr_pdf.swift -o bin/ocr_pdf      (once)
//   bin/ocr_pdf file.pdf > file.txt
//
// Prints each page as "=== Page N ===" followed by its lines, top to bottom.
// Pages scanned sideways or upside down are turned upright first.
// Lines on the same row (e.g. "Ayes:" and the names after it) are joined with spaces.
import Foundation
import PDFKit
import Vision

guard CommandLine.arguments.count == 2, let doc = PDFDocument(url: URL(fileURLWithPath: CommandLine.arguments[1])) else {
    FileHandle.standardError.write("usage: ocr_pdf file.pdf\n".data(using: .utf8)!)
    exit(2)
}

let scale: CGFloat = 3.0   // render at ~216 dpi: sharp enough for small print

// The page as a picture, turned clockwise by `turn` degrees on top of the page's own rotation.
func picture(_ page: PDFPage, turn: Int, scale: CGFloat = scale) -> CGImage? {
    let own = page.rotation
    page.rotation = (own + turn) % 360
    defer { page.rotation = own }
    let box = page.bounds(for: .mediaBox)
    let onItsSide = page.rotation % 180 != 0
    let w = Int((onItsSide ? box.height : box.width) * scale), h = Int((onItsSide ? box.width : box.height) * scale)
    guard let ctx = CGContext(data: nil, width: w, height: h, bitsPerComponent: 8, bytesPerRow: 0,
                              space: CGColorSpaceCreateDeviceRGB(),
                              bitmapInfo: CGImageAlphaInfo.noneSkipLast.rawValue) else { return nil }
    ctx.setFillColor(CGColor(red: 1, green: 1, blue: 1, alpha: 1))
    ctx.fill(CGRect(x: 0, y: 0, width: w, height: h))
    ctx.scaleBy(x: scale, y: scale)
    page.draw(with: .mediaBox, to: ctx)
    return ctx.makeImage()
}

func recognize(_ image: CGImage) -> [VNRecognizedTextObservation] {
    let request = VNRecognizeTextRequest()
    request.recognitionLevel = .accurate
    request.usesLanguageCorrection = true
    request.recognitionLanguages = ["en-US"]
    try? VNImageRequestHandler(cgImage: image, options: [:]).perform([request])
    return request.results ?? []
}

// How far to turn the page clockwise so its writing is upright. Text recognition reads sideways and
// upside-down lines too, but then the lines come out in the wrong order. Each line's corners follow
// the writing, so the direction from its first corner to its second shows which way it runs.
// Longer lines count for more.
func turnNeeded(_ found: [VNRecognizedTextObservation], _ image: CGImage) -> Int {
    var weight = [0: 0, 90: 0, 180: 0, 270: 0]
    for o in found {
        guard let t = o.topCandidates(1).first?.string, t.count >= 4 else { continue }
        let dx = (o.topRight.x - o.topLeft.x) * CGFloat(image.width)
        let dy = (o.topRight.y - o.topLeft.y) * CGFloat(image.height)   // y grows upwards
        let turn = abs(dx) >= abs(dy) ? (dx >= 0 ? 0 : 180) : (dy > 0 ? 90 : 270)
        weight[turn]! += t.count
    }
    let best = weight.max { $0.value < $1.value }!
    return best.value > 2 * weight[0]! ? best.key : 0
}

for i in 0..<doc.pageCount {
    guard let page = doc.page(at: i), let image = picture(page, turn: 0) else { continue }
    var found = recognize(image)
    let turn = turnNeeded(found, image)
    if turn != 0, let turned = picture(page, turn: turn) {
        FileHandle.standardError.write("page \(i + 1) turned \(turn)\n".data(using: .utf8)!)
        found = recognize(turned)
    }
    // Text recognition now and then skips a whole line (often a centred heading, such as a resolution's
    // number). A second look at a larger size catches most of them: add lines where the first look found nothing.
    if let larger = picture(page, turn: turn, scale: scale * 4 / 3) {
        let first = found.map { $0.boundingBox }
        for o in recognize(larger) {
            let b = o.boundingBox
            let seen = first.contains { f in
                let x = min(f.maxX, b.maxX) - max(f.minX, b.minX), y = min(f.maxY, b.maxY) - max(f.minY, b.minY)
                return x > 0 && y > 0.3 * min(f.height, b.height)
            }
            if !seen, o.confidence >= 0.5, (o.topCandidates(1).first?.string.count ?? 0) >= 3 { found.append(o) }
        }
    }
    let obs = found.compactMap { o -> (CGRect, String)? in
        guard let t = o.topCandidates(1).first?.string else { return nil }
        return (o.boundingBox, t)
    }
    // Group into rows: boxes whose vertical centres are within half a line height.
    let sorted = obs.sorted { $0.0.midY > $1.0.midY }
    var rows: [[(CGRect, String)]] = []
    for o in sorted {
        if let last = rows.last?.first, abs(last.0.midY - o.0.midY) < min(last.0.height, o.0.height) * 0.5 {
            rows[rows.count - 1].append(o)
        } else {
            rows.append([o])
        }
    }
    print("=== Page \(i + 1) ===")
    for r in rows {
        print(r.sorted { $0.0.minX < $1.0.minX }.map { $0.1 }.joined(separator: "  "))
    }
    print("")
}
