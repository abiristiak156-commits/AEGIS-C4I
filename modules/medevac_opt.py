"""
Project: AEGIS-C4I (AI-Driven Resilient Tactical C2 Framework)
Module 10: Autonomous Battlefield MEDEVAC Route & Resource Optimizer
Lead Developer: Istiak Abir
Research Support, Ideation & Information Gathering: Nusrat Jahan Orin
Department: Information and Communication Engineering (ICE), BAUET
"""

import numpy as np

class MedevacOptimizer:
    def __init__(self, hospitals, units):
        """
        hospitals: ফিল্ড হাসপাতালগুলোর নাম ও অবস্থান (মিটারে)
        units: উদ্ধারকারী হেলিকপ্টার/অ্যাম্বুলেন্সের নাম, অবস্থান ও গতি (মিটার/সেকেন্ড)
        """
        self.hospitals = hospitals
        self.units = units

    def dispatch_best_unit(self, incident_pos, danger_zone):
        """
        আক্রান্ত স্থানের জন্য সবচেয়ে দ্রুত ও নিরাপদ উদ্ধারকারী ইউনিট ও হাসপাতাল নির্বাচন করে।
        """
        incident = np.array(incident_pos, dtype=float)
        danger = np.array(danger_zone, dtype=float)
        best_plan = None
        min_total_time = float("inf")

        for u_name, u_info in self.units.items():
            u_pos = np.array(u_info["pos"], dtype=float)
            speed = u_info["speed"]

            # উদ্ধারকারী ইউনিট থেকে আক্রান্ত স্থানে যাওয়ার দূরত্ব
            dist_to_incident = np.linalg.norm(u_pos - incident)

            for h_name, h_pos in self.hospitals.items():
                h_coord = np.array(h_pos, dtype=float)
                dist_to_hospital = np.linalg.norm(incident - h_coord)

                # ডেঞ্জার জোনের কাছাকাছি হলে রিস্ক পেনাল্টি (Risk Weight) যুক্ত করা
                risk_dist = np.linalg.norm((incident + h_coord) / 2 - danger)
                risk_penalty = 120.0 if risk_dist < 400.0 else 0.0

                total_time_sec = ((dist_to_incident + dist_to_hospital) / speed) + risk_penalty

                if total_time_sec < min_total_time:
                    min_total_time = total_time_sec
                    best_plan = {
                        "unit": u_name,
                        "hospital": h_name,
                        "eta_minutes": round(total_time_sec / 60.0, 2),
                        "risk_status": "REROUTED (Safe Path)" if risk_penalty > 0 else "DIRECT SAFE ROUTE"
                    }
        return best_plan

if __name__ == "__main__":
    hospitals = {
        "Field Hospital Alpha": [100, 1800],
        "Forward Surgical Base Bravo": [1900, 1700]
    }
    units = {
        "MEDEVAC-Heli-01": {"pos": [200, 200], "speed": 65.0},
        "Armored-Amb-02": {"pos": [1600, 300], "speed": 22.0}
    }

    optimizer = MedevacOptimizer(hospitals, units)
    plan = optimizer.dispatch_best_unit(incident_pos=[1350, 820], danger_zone=[1400, 900])

    print("==========================================================")
    print("  AEGIS-C4I: Module 10 (Autonomous MEDEVAC Optimizer)")
    print("  Contributors: Istiak Abir & Nusrat Jahan Orin")
    print("  Department of ICE, BAUET")
    print("==========================================================")
    print(f"Assigned Unit:    {plan['unit']}")
    print(f"Target Hospital:  {plan['hospital']}")
    print(f"Estimated Time:   {plan['eta_minutes']} minutes")
    print(f"Route Security:   {plan['risk_status']}")
