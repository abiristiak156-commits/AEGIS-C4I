"""
Project: AEGIS-C4I (AI-Driven Resilient Tactical C2 Framework)
Main Integrated Pipeline: Module 4 (Acoustic TDOA) -> Module 5 (Cyber-Defense) -> Module 10 (MEDEVAC)
Lead Developer: Istiak Abir
Research Support, Ideation & Information Gathering: Nusrat Jahan Orin
Department: Information and Communication Engineering (ICE), BAUET
"""

import numpy as np
from modules.acoustic_tdoa import AcousticThreatLocalizer
from modules.cyber_defense import TacticalCyberShield
from modules.medevac_opt import MedevacOptimizer

def run_aegis_pipeline():
    print("==================================================================")
    print("   AEGIS-C4I: INTEGRATED TACTICAL COMMAND & CONTROL SYSTEM")
    print("   Contributors: Istiak Abir & Nusrat Jahan Orin")
    print("   Department of ICE, BAUET")
    print("==================================================================\n")

    # ধাপ ১: মডিউল ৪ - অ্যাকোস্টিক সেন্সর থেকে বিস্ফোরণের স্থান শনাক্ত করা
    sensors = [[0, 0], [2000, 0], [2000, 2000], [0, 2000]]
    true_attack_pos = [1350.0, 820.0]
    
    localizer = AcousticThreatLocalizer(sensors)
    tdoa_signals = localizer.simulate_explosion_tdoa(true_attack_pos, noise_std=0.001)
    detected_pos = localizer.localize_threat(tdoa_signals)
    error_m = np.linalg.norm(np.array(true_attack_pos) - detected_pos)

    print(f"[STEP 1 - MODULE 4: ACOUSTIC LOCALIZATION]")
    print(f" -> Explosion Detected at: X={detected_pos[0]:.2f}m, Y={detected_pos[1]:.2f}m (Error: {error_m:.2f}m)\n")

    # ধাপ ২: মডিউল ৫ - কমান্ড সেন্টারে আসা ডেটা সাইবার অ্যাটাক মুক্ত কি না যাচাই করা
    shield = TacticalCyberShield()
    shield.train_baseline()
    incoming_telemetry = [51.5, 12.2, 1.4]  # Normal verified sensor packet
    security_status = shield.inspect_telemetry(incoming_telemetry)

    print(f"[STEP 2 - MODULE 5: CYBER-DEFENSE SHIELD]")
    print(f" -> Telemetry Packet Verification: {security_status}\n")

    # ধাপ ৩: মডিউল ১০ - ডেটা নিরাপদ হলে স্বয়ংক্রিয়ভাবে MEDEVAC উদ্ধার পরিকল্পনা তৈরি করা
    if "SAFE" in security_status:
        hospitals = {
            "Field Hospital Alpha": [100, 1800],
            "Forward Surgical Base Bravo": [1900, 1700]
        }
        units = {
            "MEDEVAC-Heli-01": {"pos": [200, 200], "speed": 65.0},
            "Armored-Amb-02": {"pos": [1600, 300], "speed": 22.0}
        }
        optimizer = MedevacOptimizer(hospitals, units)
        evac_plan = optimizer.dispatch_best_unit(incident_pos=detected_pos, danger_zone=detected_pos)

        print(f"[STEP 3 - MODULE 10: AUTONOMOUS MEDEVAC OPTIMIZER]")
        print(f" -> Dispatched Unit:   {evac_plan['unit']}")
        print(f" -> Destination:       {evac_plan['hospital']}")
        print(f" -> Estimated Arrival: {evac_plan['eta_minutes']} minutes")
        print(f" -> Tactical Routing:  {evac_plan['risk_status']}")
    else:
        print("[ALERT] Telemetry compromised! Autonomous dispatch halted.")

    print("\n==================================================================")

if __name__ == "__main__":
    run_aegis_pipeline()
