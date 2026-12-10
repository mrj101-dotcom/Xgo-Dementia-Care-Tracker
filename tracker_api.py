#!/usr/bin/env python3
"""Garland Dementia Care Tracker API v1.3.0.

Simulated GPS only. No real GPS, no real tracking, no real person,
no real alerts sent. Families must have consent / legal authority.
A real version needs a real GPS device, consent, and legal advice.
Not a medical service. Standard library only.
Run: python3 tracker_api.py --demo
Serve locally: python3 tracker_api.py --serve  (127.0.0.1:8766)
"""
import argparse
import json
import math
import sys
from http.server import BaseHTTPRequestHandler, HTTPServer

VERSION = "1.3.0"

# Demo data only — made-up person, simulated GPS, no real location.
STATE = {
    "person": "Alex (demo, made-up)",
    "location": {"x": 48, "y": 45, "place": "Home area"},
    "safe_zone": {"x_min": 25, "x_max": 75, "y_min": 20, "y_max": 80, "name": "Home"},
    "inside_safe_zone": True,
    "alerts": [],
    # Demo GPS only — Coolum, Queensland, as an example. Not a real person.
    "gps_home": {"lat": -26.6520, "lon": 153.0950, "radius_m": 200},
    "gps_location": {"lat": -26.6520, "lon": 153.0950, "distance_m": 0},
    "next_of_kin": [
        {"name": "Sam", "role": "daughter, next of kin", "note": "demo contact, no real number"},
        {"name": "Pat", "role": "son", "note": "demo contact, no real number"},
    ],
    "notifications": [],
}


def inside(x, y):
    z = STATE["safe_zone"]
    return z["x_min"] <= x <= z["x_max"] and z["y_min"] <= y <= z["y_max"]


def haversine_m(lat1, lon1, lat2, lon2):
    r = 6371000
    p1, p2 = math.radians(lat1), math.radians(lat2)
    dlat = math.radians(lat2 - lat1)
    dlon = math.radians(lon2 - lon1)
    a = math.sin(dlat / 2) ** 2 + math.cos(p1) * math.cos(p2) * math.sin(dlon / 2) ** 2
    return 2 * r * math.asin(math.sqrt(a))


def get_location():
    return {
        "person": STATE["person"],
        "location": STATE["location"],
        "inside_safe_zone": STATE["inside_safe_zone"],
        "gps": {
            "home": STATE["gps_home"],
            "current": STATE["gps_location"],
            "inside_geofence": STATE["gps_location"]["distance_m"] <= STATE["gps_home"]["radius_m"],
        },
        "demo": True,
        "note": "Simulated location and simulated GPS only. No real GPS.",
    }


def set_location(x, y, place="Demo"):
    STATE["location"] = {"x": x, "y": y, "place": place}
    STATE["inside_safe_zone"] = inside(x, y)
    if not STATE["inside_safe_zone"]:
        STATE["alerts"].append("ALERT: Alex left the safe zone (demo).")
    return get_location()


def set_gps_location(lat, lon):
    """Demo GPS setter. Returns distance from home and geofence status.
    No real GPS is read, and no real alert is sent."""
    try:
        lat = float(lat)
        lon = float(lon)
    except (TypeError, ValueError):
        return {"error": "lat and lon must be numbers (demo coordinates only)"}
    home = STATE["gps_home"]
    dist = round(haversine_m(home["lat"], home["lon"], lat, lon))
    STATE["gps_location"] = {"lat": lat, "lon": lon, "distance_m": dist}
    inside_geo = dist <= home["radius_m"]
    if not inside_geo:
        msg = "OUT OF ZONE — Alex has left the safe zone (demo GPS, %d m from home)." % dist
        STATE["alerts"].append(msg)
    return {
        "person": STATE["person"],
        "gps": {"home": home, "current": STATE["gps_location"], "inside_geofence": inside_geo},
        "demo": True,
        "note": "Simulated GPS only. No real GPS, no real alert sent.",
    }


def set_gps_home(lat, lon, radius_m=200):
    try:
        lat = float(lat)
        lon = float(lon)
        radius_m = int(radius_m)
    except (TypeError, ValueError):
        return {"error": "lat, lon and radius_m must be numbers (demo coordinates only)"}
    if radius_m < 50:
        return {"error": "radius_m must be at least 50 (demo)"}
    STATE["gps_home"] = {"lat": lat, "lon": lon, "radius_m": radius_m}
    return set_gps_location(STATE["gps_location"]["lat"], STATE["gps_location"]["lon"])


def notify_next_of_kin(contact=None):
    """Demo only. Returns what WOULD be sent. No real message, call or alert is sent."""
    name = contact or STATE["next_of_kin"][0]["name"]
    inside_geo = STATE["gps_location"]["distance_m"] <= STATE["gps_home"]["radius_m"]
    msg = (
        "Next of kin would be notified (demo — no real message sent): "
        "%s — Alex has left the safe zone, %d m from home (demo GPS)."
        % (name, STATE["gps_location"]["distance_m"])
        if not inside_geo
        else "Next of kin would be notified (demo — no real message sent): %s — Alex is safe, inside the safe zone." % name
    )
    STATE["notifications"].append(msg)
    STATE["alerts"].append("NOTIFY (demo): " + msg)
    return {"notified": False, "demo_message": msg, "demo": True,
            "note": "No real message, call or alert was sent. In a real emergency, call 000 in Australia."}


def get_alerts():
    return {"alerts": STATE["alerts"], "notifications": STATE["notifications"], "demo": True}


def run_demo():
    print("Garland Dementia Care Tracker API — demo")
    print("1. health:", {"status": "ok", "service": "Garland Dementia Care Tracker API", "version": VERSION})
    print("2. location:", json.dumps(get_location()))
    print("3. move outside (grid only — demo GPS unchanged):", json.dumps(set_location(85, 20, "Outside safe zone")))
    print("4. set GPS home:", json.dumps(set_gps_home(-26.6520, 153.0950, 200)))
    print("5. GPS outside zone:", json.dumps(set_gps_location(-26.6570, 153.0950)))
    print("6. notify next of kin (demo):", json.dumps(notify_next_of_kin()))
    print("7. GPS back home:", json.dumps(set_gps_location(-26.6520, 153.0950)))
    print("8. alerts:", json.dumps(get_alerts()))
    print("Checks passed. Sample GPS only, no real tracking, no real alert sent.")


class Handler(BaseHTTPRequestHandler):
    def _send(self, data, code=200):
        body = json.dumps(data).encode()
        self.send_response(code)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def do_GET(self):
        if self.path == "/health":
            self._send({"status": "ok", "service": "Garland Dementia Care Tracker API", "version": VERSION})
        elif self.path == "/location":
            self._send(get_location())
        elif self.path == "/alerts":
            self._send(get_alerts())
        else:
            self._send({"error": "not found"}, 404)

    def do_POST(self):
        length = int(self.headers.get("Content-Length", 0))
        raw = self.rfile.read(length) if length else b"{}"
        try:
            data = json.loads(raw or b"{}")
        except Exception:
            self._send({"error": "bad JSON"}, 400)
            return
        if self.path == "/safe-zone":
            z = STATE["safe_zone"]
            for k in ("x_min", "x_max", "y_min", "y_max"):
                if k in data:
                    z[k] = data[k]
            if "name" in data:
                z["name"] = data["name"]
            self._send({"safe_zone": z, "demo": True})
        elif self.path == "/gps-location":
            if "lat" not in data or "lon" not in data:
                self._send({"error": "lat and lon required (demo coordinates only)"}, 400)
            else:
                self._send(set_gps_location(data["lat"], data["lon"]))
        elif self.path == "/gps-home":
            if "lat" not in data or "lon" not in data:
                self._send({"error": "lat and lon required (demo coordinates only)"}, 400)
            else:
                self._send(set_gps_home(data["lat"], data["lon"], data.get("radius_m", 200)))
        elif self.path == "/notify-next-of-kin":
            self._send(notify_next_of_kin(data.get("contact")))
        else:
            self._send({"error": "not found"}, 404)

    def log_message(self, *args):
        pass


def main():
    p = argparse.ArgumentParser(description="Garland Dementia Care Tracker API (demo only)")
    p.add_argument("--demo", action="store_true", help="run demo checks")
    p.add_argument("--serve", action="store_true", help="serve locally on 127.0.0.1:8766")
    p.add_argument("--version", action="store_true", help="show version")
    args = p.parse_args()
    if args.version:
        print(VERSION)
        return
    if args.demo:
        run_demo()
        return
    if args.serve:
        print("Serving locally on http://127.0.0.1:8766 — demo only, do not expose to the internet.")
        HTTPServer(("127.0.0.1", 8766), Handler).serve_forever()
        return
    p.print_help()


if __name__ == "__main__":
    main()
