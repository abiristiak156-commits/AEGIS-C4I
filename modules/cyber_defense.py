"""
Project: AEGIS-C4I (AI-Driven Resilient Tactical C2 Framework)
Module 5: Tactical Cyber-Defense & Telemetry Intrusion Detection (IDS)
Lead Developer: Istiak Abir
Research Support, Ideation & Information Gathering: Nusrat Jahan Orin
Department: Information and Communication Engineering (ICE), BAUET
"""

import numpy as np
from sklearn.ensemble import IsolationForest

class TacticalCyberShield:
    def __init__(self, contamination=0.1):
        self.model = IsolationForest(contamination=contamination, random_state=42)

    def train_baseline(self):
        normal_traffic = np.random.normal(
            loc=[50.0, 12.0, 1.5], 
            scale=[5.0, 2.0, 0.3], 
            size=(200, 3)
        )
        self.model.fit(normal_traffic)

    def inspect_telemetry(self, packet_features):
        prediction = self.model.predict([packet_features])[0]
        return "SAFE (Verified)" if prediction == 1 else "ALERT: CYBER ATTACK / SPOOFING DETECTED!"

if __name__ == "__main__":
    shield = TacticalCyberShield()
    shield.train_baseline()

    normal_packet = [52.0, 11.5, 1.4]
    attack_packet = [450.0, 185.0, 42.0]

    print("==========================================================")
    print("  AEGIS-C4I: Module 5 (Tactical Cyber-Defense Shield)")
    print("  Contributors: Istiak Abir & Nusrat Jahan Orin")
    print("  Department of ICE, BAUET")
    print("==========================================================")
    print(f"Normal Sensor Packet Status: {shield.inspect_telemetry(normal_packet)}")
    print(f"Suspicious Packet Status:    {shield.inspect_telemetry(attack_packet)}")
