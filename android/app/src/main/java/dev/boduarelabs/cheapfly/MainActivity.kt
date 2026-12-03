package dev.boduarelabs.cheapfly

import android.os.Bundle
import android.widget.Button
import android.widget.EditText
import android.widget.LinearLayout
import android.widget.TextView
import androidx.appcompat.app.AppCompatActivity
import org.json.JSONObject
import java.net.URL

/** Trova i voli lowbudget veri: Ryanair anywhere (niente chiavi) + trucchi. */
class MainActivity : AppCompatActivity() {

    private lateinit var out: LinearLayout
    private lateinit var status: TextView

    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)
        val root = LinearLayout(this).apply {
            orientation = LinearLayout.VERTICAL
            setBackgroundColor(0xFF0B0B0D.toInt())
            setPadding(36, 56, 36, 56)
        }
        val top = TextView(this).apply {
            text = "CHEAPFLY  •  vola spendendo poco"
            setTextColor(0xFFE8B34B.toInt()); textSize = 15f
        }
        val from = EditText(this).apply {
            hint = "Da dove? (MIL, ROM, LON…)"
            setHintTextColor(0xFF71717C.toInt())
            setTextColor(0xFFFFFFFF.toInt()); textSize = 15f
        }
        val btn = Button(this).apply { text = "Dove si vola spendendo poco?" }
        status = TextView(this).apply {
            text = "Solo andata Ryanair, prezzi veri dal sito."
            setTextColor(0xFF9A9AA2.toInt()); textSize = 12f
        }
        out = LinearLayout(this).apply { orientation = LinearLayout.VERTICAL }
        btn.setOnClickListener { search(from.text.toString().trim().uppercase()) }
        root.addView(top); root.addView(from); root.addView(btn)
        root.addView(status); root.addView(out)
        setContentView(root)
    }

    private fun search(dep: String) {
        if (dep.isEmpty()) {
            status.text = "Scrivi un aeroporto (es. MIL)."
            return
        }
        status.text = "Cerco da $dep…"
        Thread {
            try {
                // Stesso endpoint del PC (providers.py): niente chiavi.
                val api = "https://api.ryanair.com/farefinder/3/oneWayFares" +
                    "?departureAirportIataCode=$dep&language=en&limit=15" +
                    "&market=en-gb&offset=0&outboundDepartureDateFrom=" +
                    "2026-01-01&outboundDepartureDateTo=2026-12-31"
                val raw = URL(api).readText()
                val fares = JSONObject(raw).optJSONArray("fares")
                val rows = mutableListOf<Triple<String, Double, String>>()
                if (fares != null) for (i in 0 until fares.length()) {
                    val f = fares.optJSONObject(i) ?: continue
                    val arr = f.optJSONObject("arrivalAirport")
                        ?.optString("iataCode").orEmpty()
                    val ob = f.optJSONObject("outbound") ?: continue
                    var price = if (ob.has("price")) ob.optDouble("price", Double.NaN) else Double.NaN
                    if (price.isNaN()) {
                        val fa = ob.optJSONArray("fares")
                        if (fa != null && fa.length() > 0)
                            price = fa.optJSONObject(0)?.optDouble("amount", Double.NaN) ?: Double.NaN
                    }
                    val day = ob.optString("departureDate").take(10)
                    if (arr.isNotEmpty() && !price.isNaN()) rows.add(Triple(arr, price, day))
                }
                rows.sortBy { it.second }
                runOnUiThread {
                    out.removeAllViews()
                    if (rows.isEmpty()) {
                        status.text = "Niente da $dep (o API cambiata)."
                        return@runOnUiThread
                    }
                    status.text = "${rows.size} mete da $dep:"
                    for ((a, p, d) in rows) {
                        out.addView(TextView(this).apply {
                            text = "${p.toInt()}€  $dep→$a  $d"
                            setTextColor(0xFFFFFFFF.toInt()); textSize = 16f
                            setPadding(0, 10, 0, 10)
                        })
                    }
                }
            } catch (e: Exception) {
                runOnUiThread { status.text = "KO rete: ${e.message}" }
            }
        }.start()
    }
}
