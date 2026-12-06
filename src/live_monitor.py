
from scapy.all import sniff, IP, TCP, UDP, conf
from collections import defaultdict
import time


def capture_live_traffic(duration=15):

    flows = defaultdict(lambda: {
        "packets": 0,
        "bytes": 0,
        "first_seen": None,
        "last_seen": None
    })

    total_packets = 0

    def process_packet(packet):

        nonlocal total_packets

        if IP not in packet:
            return

        total_packets += 1

        source_ip = packet[IP].src
        destination_ip = packet[IP].dst
        packet_size = len(packet)

        if TCP in packet:
            protocol = "TCP"
        elif UDP in packet:
            protocol = "UDP"
        else:
            protocol = "OTHER"

        flow_key = (source_ip, destination_ip, protocol)
        current_time = time.time()

        flow = flows[flow_key]

        flow["packets"] += 1
        flow["bytes"] += packet_size

        if flow["first_seen"] is None:
            flow["first_seen"] = current_time

        flow["last_seen"] = current_time

    # Identify this computer's local IP
    route_info = conf.route.route("0.0.0.0")
    local_ip = route_info[1]

    if not local_ip or local_ip == "0.0.0.0":
        raise RuntimeError(
            "Could not identify this computer's local IP address."
        )

    # Capture only IPv4 traffic involving this computer
    capture_filter = f"ip and host {local_ip}"

    packets = sniff(
        filter=capture_filter,
        prn=process_packet,
        store=False,
        timeout=duration
    )

    return {
        "flows": dict(flows),
        "total_packets": total_packets,
        "local_ip": local_ip,
        "duration": duration
    }


def detect_suspicious_activity(flows):

    alerts = []
    destinations = defaultdict(set)

    for (source, destination, protocol), data in flows.items():

        destinations[source].add(destination)

        # Rule 1: High packet count
        if data["packets"] >= 1000:

            alerts.append({
                "Severity": "HIGH",
                "Source": source,
                "Destination": destination,
                "Reason": "High packet count in one flow"
            })

        # Rule 2: High data transfer
        if data["bytes"] >= 5_000_000:

            alerts.append({
                "Severity": "MEDIUM",
                "Source": source,
                "Destination": destination,
                "Reason": "High data transfer in one flow"
            })

    # Rule 3: Multiple destinations
    for source, destination_set in destinations.items():

        if len(destination_set) >= 50:

            alerts.append({
                "Severity": "HIGH",
                "Source": source,
                "Destination": "Multiple destinations",
                "Reason": "Unusually high destination count"
            })

    return alerts


# Standalone terminal test
if __name__ == "__main__":

    print("======================================")
    print(" AI NETWORK INTRUSION DETECTION")
    print(" LIVE NETWORK MONITOR")
    print("======================================")

    print("\nMonitoring this computer for 15 seconds...")

    try:

        result = capture_live_traffic(duration=15)

        print("\n========== CAPTURE SUMMARY ==========")

        print("Local IP:", result["local_ip"])
        print("Capture duration:", result["duration"], "seconds")
        print("Total packets:", result["total_packets"])
        print("Unique flows:", len(result["flows"]))

        print("\n========== NETWORK FLOWS ==========")

        for key, data in result["flows"].items():

            source, destination, protocol = key

            print(
                f"{source} -> {destination} | "
                f"{protocol} | "
                f"Packets: {data['packets']} | "
                f"Bytes: {data['bytes']}"
            )

        print("\n========== SECURITY ALERTS ==========")

        alerts = detect_suspicious_activity(result["flows"])

        if not alerts:
            print("No rule-based alerts triggered.")

        else:
            for alert in alerts:
                print(
                    f"[{alert['Severity']}] "
                    f"{alert['Source']} -> "
                    f"{alert['Destination']} | "
                    f"{alert['Reason']}"
                )

    except KeyboardInterrupt:
        print("\nMonitoring stopped by user.")

    except Exception as error:
        print("\nCapture error:", error)
