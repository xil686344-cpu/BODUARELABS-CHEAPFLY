import SwiftUI

/// Trova i voli lowbudget veri: Ryanair anywhere (niente chiavi) + trucchi.
@main
struct CheapflyApp: App {
    var body: some Scene {
        WindowGroup { ContentView() }
    }
}

struct Row: Identifiable {
    let id = UUID()
    let text: String
}

struct ContentView: View {
    @State private var from = ""
    @State private var status = "Solo andata Ryanair, prezzi veri dal sito."
    @State private var rows: [Row] = []
    @State private var busy = false

    var body: some View {
        ZStack {
            Color(red: 11 / 255, green: 11 / 255, blue: 13 / 255).ignoresSafeArea()
            VStack(alignment: .leading, spacing: 12) {
                Text("CHEAPFLY  •  vola spendendo poco")
                    .foregroundColor(Color(red: 232 / 255, green: 179 / 255, blue: 75 / 255))
                    .font(.headline)
                TextField("Da dove? (MIL, ROM, LON…)", text: $from)
                    .textFieldStyle(.roundedBorder)
                    .textInputAutocapitalization(.characters)
                Button(busy ? "Cerco…" : "Dove si vola spendendo poco?") { search() }
                    .buttonStyle(.borderedProminent)
                    .disabled(busy)
                Text(status).foregroundColor(.gray).font(.caption)
                List(rows) { r in
                    Text(r.text).foregroundColor(.white)
                        .listRowBackground(Color(red: 11 / 255, green: 11 / 255, blue: 13 / 255))
                }
                .listStyle(.plain)
                Spacer()
            }
            .padding()
        }
    }

    private func search() {
        let dep = from.trimmingCharacters(in: .whitespaces).uppercased()
        guard !dep.isEmpty else { status = "Scrivi un aeroporto (es. MIL)."; return }
        busy = true
        status = "Cerco da \(dep)…"
        // Stesso endpoint del PC (providers.py): niente chiavi.
        let api = "https://api.ryanair.com/farefinder/3/oneWayFares" +
            "?departureAirportIataCode=\(dep)&language=en&limit=15" +
            "&market=en-gb&offset=0&outboundDepartureDateFrom=" +
            "2026-01-01&outboundDepartureDateTo=2026-12-31"
        guard let url = URL(string: api) else { busy = false; return }
        URLSession.shared.dataTask(with: url) { data, _, err in
            DispatchQueue.main.async {
                busy = false
                guard let data = data, err == nil,
                      let root = try? JSONSerialization.jsonObject(with: data) as? [String: Any],
                      let fares = root["fares"] as? [[String: Any]] else {
                    status = "KO rete o API cambiata."
                    return
                }
                var out: [(String, Double, String)] = []
                for f in fares {
                    guard let arr = (f["arrivalAirport"] as? [String: Any])?["iataCode"] as? String,
                          !arr.isEmpty,
                          let ob = f["outbound"] as? [String: Any] else { continue }
                    var price: Double?
                    if let p = ob["price"] as? Double { price = p }
                    else if let fa = ob["fares"] as? [[String: Any]] {
                        price = fa.first?["amount"] as? Double
                    }
                    let day = ((ob["departureDate"] as? String) ?? "").prefix(10)
                    if let p = price { out.append((arr, p, String(day))) }
                }
                out.sort { $0.1 < $1.1 }
                if out.isEmpty {
                    status = "Niente da \(dep) (o API cambiata)."
                    return
                }
                status = "\(out.count) mete da \(dep):"
                rows = out.map { Row(text: "\(Int($0.1))€  \(dep)→\($0.0)  \($0.2)") }
            }
        }.resume()
    }
}
